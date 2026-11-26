from masar.spark import get_spark
from delta.tables import DeltaTable
from pyspark.sql import functions as F

spark = get_spark("proof")
spark.sparkContext.setLogLevel("ERROR")

counts = {
    "bronze/trips": 48200,
    "bronze/drivers": 1850,
    "bronze/gps_pings": 120000,
    "silver/trips": 44371,
    "gold/trip_features": 44371,
    "gold/training_set": 44371
}

for path, expected in counts.items():
    n = spark.read.format("delta").load("lakehouse/" + path).count()
    print(path, n)
    assert n == expected

path = "lakehouse/silver/trips"
dt = DeltaTable.forPath(spark, path)
version = dt.history(1).first()["version"]
trip = dt.toDF().first()["trip_id"]

try:
    dt.delete(F.col("trip_id") == trip)
    old = spark.read.format("delta").option("versionAsOf", version).load(path).count()
    new = dt.toDF().count()
    print("Older version:", old)
    print("Latest version:", new)
    assert old != new
finally:
    dt.restoreToVersion(version)

assert dt.toDF().count() == 44371
dt.history().select("version", "operation").show()
print("PASS: Time Travel")
print("PASS: All layer counts")

from masar.spark import get_spark
from pyspark.sql import functions as F
from pyspark.sql.window import Window

spark = get_spark("leakage-check")

silver = spark.table("silver.trips")
gold = spark.read.format("delta").load("lakehouse/gold/trip_features")

w = Window.partitionBy("city").orderBy(
    F.col("started_at").cast("long")
).rangeBetween(-3600, -1)

expected = silver.withColumn(
    "expected_demand", F.count("*").over(w)
).select("trip_id", "expected_demand")

bad = gold.join(expected, "trip_id").filter(
    F.col("zone_demand_prev_hr") != F.col("expected_demand")
).count()

print("Leakage mismatches:", bad)
assert bad == 0
print("PASS: Temporal leakage check")

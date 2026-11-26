from masar.spark import get_spark
from pyspark.sql import functions as F

def evolve():
    spark = get_spark("evolve")
    path = "lakehouse/scratch/schema_demo"

    base = spark.table("silver.trips").limit(5)
    base.write.format("delta").mode("overwrite").option(
        "overwriteSchema", "true"
    ).save(path)

    new = base.withColumn("promo_code", F.lit("MASAR10"))

    new.write.format("delta").mode("append").option(
        "mergeSchema", "true"
    ).save(path)

    result = spark.read.format("delta").load(path)
    assert "promo_code" in result.columns
    result.select("trip_id", "promo_code").show()
    print("PASS: Schema evolution successful")

if __name__ == "__main__":
    evolve()

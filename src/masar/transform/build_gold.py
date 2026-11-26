from masar.spark import get_spark
from pyspark.sql import functions as F
from pyspark.sql.window import Window

def build_trip_features():
    spark = get_spark("build-gold")
    trips = spark.table("silver.trips")

    w = Window.partitionBy("city").orderBy(
        F.col("started_at").cast("long")
    ).rangeBetween(-3600, -1)

    features = trips.withColumn(
        "zone_demand_prev_hr", F.count("*").over(w)
    ).select(
        "trip_id", "city", "started_at",
        "start_hour", "is_night", "surge_multiplier",
        "zone_demand_prev_hr",
        F.lit("v1").alias("_feature_version")
    )

    features.write.format("delta").mode("overwrite").save(
        "lakehouse/gold/trip_features"
    )

    count = features.count()
    assert count == 44371
    print(f"Gold trip_features: {count} rows")

if __name__ == "__main__":
    build_trip_features()

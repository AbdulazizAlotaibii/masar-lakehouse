from masar.spark import get_spark

def build_training_set():
    spark = get_spark("training-set")

    features = spark.read.format("delta").load(
        "lakehouse/gold/trip_features"
    )

    labels = spark.table("silver.trips").selectExpr(
        "trip_id", "duration_min AS label"
    )

    training = features.join(labels, "trip_id", "inner")

    forbidden = {
        "rider_id", "driver_id", "dropoff_geohash",
        "fare_sar", "fare_per_km", "ended_at",
        "duration_min", "distance_km"
    }

    assert not forbidden.intersection(training.columns)
    assert training.filter("label IS NULL").count() == 0

    training.write.format("delta").mode("overwrite").save(
        "lakehouse/gold/training_set"
    )

    count = training.count()
    assert count == 44371

    print(f"Training set: {count} rows")
    print("PASS: No raw PII columns")
    print("PASS: Forbidden feature check")

if __name__ == "__main__":
    build_training_set()

from masar.spark import get_spark
from pyspark.sql import functions as F

def test_constraint():
    spark = get_spark("break-it")
    df = spark.table("silver.trips")
    before = df.count()
    bad = df.limit(1).withColumn("fare_sar", F.lit(-100.0))

    try:
        bad.write.format("delta").mode("append").saveAsTable("silver.trips")
    except Exception as exc:
        if "positive_fare" not in str(exc).lower():
            raise
        print("PASS: Bad insert rejected")
    else:
        raise RuntimeError("FAIL: Bad insert accepted")

    after = spark.table("silver.trips").count()
    assert before == after
    print(f"Rows unchanged: {after}")

if __name__ == "__main__":
    test_constraint()

from masar.spark import get_spark

def enforce():
    spark = get_spark("enforce-silver")
    properties = spark.sql("SHOW TBLPROPERTIES silver.trips")
    keys = {r.key.lower() for r in properties.collect()}
    if "delta.constraints.positive_fare" not in keys:
        spark.sql("""
            ALTER TABLE silver.trips
            ADD CONSTRAINT positive_fare CHECK (fare_sar > 0)
        """)
    print("Constraint positive_fare enabled")

if __name__ == "__main__":
    enforce()

from configs.spark.spark_session import (
    get_spark_session,
    stop_spark_session,
)

spark = get_spark_session("Glue Test")

try:
    print("=" * 80)
    print("SHOW CATALOGS")
    print("=" * 80)

    spark.sql("SHOW CATALOGS").show(truncate=False)

    print("=" * 80)
    print("SHOW NAMESPACES")
    print("=" * 80)

    spark.sql("SHOW NAMESPACES IN lakehouse").show(truncate=False)

finally:
    stop_spark_session(spark)
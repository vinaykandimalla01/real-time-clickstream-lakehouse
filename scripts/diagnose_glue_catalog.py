"""
Diagnose Spark + Iceberg + AWS Glue Catalog configuration.

This script prints the effective Spark configuration used by
the Iceberg catalog before any SQL is executed.
"""

from configs.spark.spark_session import (
    get_spark_session,
    stop_spark_session,
)

from configs.settings import (
    ICEBERG_CATALOG,
)


def print_config(spark, key: str) -> None:
    """
    Safely print a Spark configuration value.
    """

    try:
        value = spark.conf.get(key)
    except Exception:
        value = "<NOT SET>"

    print(f"{key:<70} {value}")


def main() -> None:

    spark = get_spark_session("Glue Catalog Diagnostics")

    try:

        print("\n" + "=" * 100)
        print("SPARK + ICEBERG CONFIGURATION")
        print("=" * 100)

        keys = [

            # Spark
            "spark.version",
            "spark.master",

            # SQL
            "spark.sql.extensions",
            "spark.sql.defaultCatalog",

            # Catalog
            f"spark.sql.catalog.{ICEBERG_CATALOG}",
            f"spark.sql.catalog.{ICEBERG_CATALOG}.catalog-impl",
            f"spark.sql.catalog.{ICEBERG_CATALOG}.warehouse",
            f"spark.sql.catalog.{ICEBERG_CATALOG}.io-impl",
            f"spark.sql.catalog.{ICEBERG_CATALOG}.client.region",
            f"spark.sql.catalog.{ICEBERG_CATALOG}.cache-enabled",

            # S3A
            "spark.hadoop.fs.s3a.impl",
            "spark.hadoop.fs.s3a.aws.credentials.provider",
            "spark.hadoop.fs.s3a.endpoint",

            # Iceberg
            "spark.sql.iceberg.write-format.default",

            # Serializer
            "spark.serializer",

            # Adaptive Execution
            "spark.sql.adaptive.enabled",

            # Packages
            "spark.jars.packages",
        ]

        for key in keys:
            print_config(spark, key)

        print("\n" + "=" * 100)
        print("AVAILABLE CATALOGS")
        print("=" * 100)

        spark.sql("SHOW CATALOGS").show(truncate=False)

        print("\n" + "=" * 100)
        print("CURRENT DATABASE")
        print("=" * 100)

        spark.sql("SELECT current_catalog(), current_database()").show(
            truncate=False
        )

    finally:
        stop_spark_session(spark)


if __name__ == "__main__":
    main()
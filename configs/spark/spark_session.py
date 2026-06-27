"""
Reusable SparkSession configuration for the
Real-Time Clickstream Analytics &
Financial Reconciliation Lakehouse.
"""

from pyspark.sql import SparkSession

from configs.settings import (
    AWS_REGION,
    SPARK_APP_NAME,
    SPARK_MASTER,
    ICEBERG_CATALOG,
    WAREHOUSE_PATH,
    ICEBERG_VERSION,
    ICEBERG_AWS_BUNDLE_VERSION,
    HADOOP_AWS_VERSION,
    SPARK_SQL_KAFKA_VERSION,
    S3A_CREDENTIALS_PROVIDER,
    DEFAULT_FILE_FORMAT,
)


def get_spark_session(
    app_name: str = SPARK_APP_NAME,
) -> SparkSession:
    """
    Creates or returns a production-ready SparkSession configured for:

    - Apache Spark 3.5
    - Apache Iceberg
    - AWS Glue Data Catalog
    - Amazon S3 (Iceberg S3FileIO)
    - Amazon S3A (Spark checkpoints & non-Iceberg paths)
    """

    spark = (
        SparkSession.builder
        .master(SPARK_MASTER)
        .appName(app_name)

        # ==========================================================
        # Required Packages
        # ==========================================================
        .config(
            "spark.jars.packages",
            ",".join(
                [
                    f"org.apache.iceberg:iceberg-spark-runtime-3.5_2.12:{ICEBERG_VERSION}",
                    f"org.apache.iceberg:iceberg-aws-bundle:{ICEBERG_AWS_BUNDLE_VERSION}",
                    f"org.apache.spark:spark-sql-kafka-0-10_2.12:{SPARK_SQL_KAFKA_VERSION}",
                    f"org.apache.hadoop:hadoop-aws:{HADOOP_AWS_VERSION}",
                ]
            ),
        )

        # ==========================================================
        # Iceberg SQL Extensions
        # ==========================================================
        .config(
            "spark.sql.extensions",
            "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions",
        )

        # ==========================================================
        # Default Catalog
        # ==========================================================
        .config(
            "spark.sql.defaultCatalog",
            ICEBERG_CATALOG,
        )

        # ==========================================================
        # Iceberg Glue Catalog
        # ==========================================================
        .config(
            f"spark.sql.catalog.{ICEBERG_CATALOG}",
            "org.apache.iceberg.spark.SparkCatalog",
        )
        .config(
            f"spark.sql.catalog.{ICEBERG_CATALOG}.catalog-impl",
            "org.apache.iceberg.aws.glue.GlueCatalog",
        )
        .config(
            f"spark.sql.catalog.{ICEBERG_CATALOG}.warehouse",
            WAREHOUSE_PATH,
        )
        .config(
            f"spark.sql.catalog.{ICEBERG_CATALOG}.io-impl",
            "org.apache.iceberg.aws.s3.S3FileIO",
        )
        .config(
            f"spark.sql.catalog.{ICEBERG_CATALOG}.client.region",
            AWS_REGION,
        )
        .config(
            f"spark.sql.catalog.{ICEBERG_CATALOG}.cache-enabled",
            "true",
        )

        # ==========================================================
        # Hadoop S3A Configuration
        # ==========================================================
        .config(
            "spark.hadoop.fs.s3a.impl",
            "org.apache.hadoop.fs.s3a.S3AFileSystem",
        )
        .config(
            "spark.hadoop.fs.s3a.endpoint",
            f"s3.{AWS_REGION}.amazonaws.com",
        )
        .config(
            "spark.hadoop.fs.s3a.aws.credentials.provider",
            S3A_CREDENTIALS_PROVIDER,
        )

        # ==========================================================
        # Spark SQL Configuration
        # ==========================================================
        .config(
            "spark.sql.session.timeZone",
            "UTC",
        )
        .config(
            "spark.sql.shuffle.partitions",
            "8",
        )
        .config(
            "spark.sql.adaptive.enabled",
            "true",
        )
        .config(
            "spark.sql.adaptive.coalescePartitions.enabled",
            "true",
        )

        # ==========================================================
        # Iceberg Defaults
        # ==========================================================
        .config(
            "spark.sql.iceberg.write-format.default",
            DEFAULT_FILE_FORMAT,
        )

        # ==========================================================
        # Performance
        # ==========================================================
        .config(
            "spark.serializer",
            "org.apache.spark.serializer.KryoSerializer",
        )

        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")

    return spark


def stop_spark_session(spark: SparkSession | None) -> None:
    """
    Gracefully stops the SparkSession.
    """

    if spark:
        spark.stop()


# ==========================================================
# MAIN (Smoke Test)
# ==========================================================

if __name__ == "__main__":
    spark = None

    try:
        spark = get_spark_session("Spark Smoke Test")

        print("=" * 70)
        print("Spark Session Started Successfully")
        print("=" * 70)
        print(f"Spark Version      : {spark.version}")
        print(f"Spark Master       : {spark.sparkContext.master}")
        print(f"Application Name   : {spark.sparkContext.appName}")
        print(
            f"Default Catalog    : "
            f"{spark.conf.get('spark.sql.defaultCatalog')}"
        )
        print("=" * 70)

        print("\nAvailable Databases:\n")
        spark.sql("SHOW DATABASES").show(truncate=False)

        print("\nSpark configuration verified successfully.")

    except Exception as exc:
        print("\nSpark smoke test failed.")
        print(f"Reason: {exc}")
        raise

    finally:
        stop_spark_session(spark)
        print("\nSpark Session Stopped Successfully")
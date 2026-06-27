"""
Validate Spark, Iceberg, AWS Glue Catalog, and S3FileIO wiring.

This script is read-only. Namespace provisioning belongs in
scripts/create_namespaces.py.
"""

from configs.settings import (
    AWS_REGION,
    BRONZE_DATABASE,
    GOLD_DATABASE,
    ICEBERG_CATALOG,
    ICEBERG_NAMESPACE_LOCATIONS,
    SILVER_DATABASE,
)
from configs.spark.spark_session import get_spark_session, stop_spark_session
from configs.aws.glue_catalog import get_database_location_uri

import boto3


def validate_glue_location_uri(
    glue_client,
    namespace: str,
    expected_location_uri: str,
) -> None:
    actual_location_uri = get_database_location_uri(
        glue_client,
        namespace,
    )

    if actual_location_uri != expected_location_uri:
        raise ValueError(
            "Glue database LocationUri mismatch for "
            f"{namespace}: expected {expected_location_uri}, "
            f"found {actual_location_uri}"
        )


def main() -> None:
    spark = get_spark_session("Validate Glue Iceberg Catalog")
    glue = boto3.client(
        "glue",
        region_name=AWS_REGION,
    )

    try:
        for namespace in (
            BRONZE_DATABASE,
            SILVER_DATABASE,
            GOLD_DATABASE,
        ):
            validate_glue_location_uri(
                glue,
                namespace,
                ICEBERG_NAMESPACE_LOCATIONS[namespace],
            )

            spark.sql(
                f"DESCRIBE NAMESPACE {ICEBERG_CATALOG}.{namespace}"
            ).show(
                truncate=False
            )

        spark.sql(f"SHOW NAMESPACES IN {ICEBERG_CATALOG}").show(
            truncate=False
        )
    finally:
        stop_spark_session(spark)


if __name__ == "__main__":
    main()

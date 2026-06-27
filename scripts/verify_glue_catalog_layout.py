"""
Verify the AWS Glue Catalog and S3 layout for Iceberg tables.
"""

from urllib.parse import urlparse

import boto3

from configs.aws.glue_catalog import get_database_location_uri
from configs.settings import (
    AWS_REGION,
    BRONZE_DATABASE,
    ICEBERG_CATALOG,
    ICEBERG_NAMESPACE_LOCATIONS,
    S3_BUCKET,
    WAREHOUSE_PATH,
)
from configs.spark.spark_session import (
    get_spark_session,
    stop_spark_session,
)
from lakehouse.bronze.schemas.clickstream_schema import (
    TABLE_IDENTIFIER as CLICKSTREAM_TABLE_IDENTIFIER,
    TABLE_NAME as CLICKSTREAM_TABLE_NAME,
)


def s3_uri_to_bucket_prefix(s3_uri: str) -> tuple[str, str]:
    parsed = urlparse(s3_uri)

    if parsed.scheme != "s3":
        raise ValueError(f"Expected s3 URI, found: {s3_uri}")

    return parsed.netloc, parsed.path.lstrip("/")


def s3_prefix_exists(s3_client, bucket: str, prefix: str) -> bool:
    response = s3_client.list_objects_v2(
        Bucket=bucket,
        Prefix=prefix,
        MaxKeys=1,
    )

    return response.get("KeyCount", 0) > 0


def assert_equal(
    label: str,
    actual: str | None,
    expected: str,
) -> None:
    if actual != expected:
        raise AssertionError(
            f"{label}: expected {expected}, found {actual}"
        )

    print(f"OK: {label}: {actual}")


def normalize_s3_uri(s3_uri: str) -> str:
    return s3_uri.rstrip("/")


def assert_true(label: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(label)

    print(f"OK: {label}")


def table_location(spark, table_identifier: str) -> str:
    rows = spark.sql(
        f"DESCRIBE TABLE EXTENDED {table_identifier}"
    ).collect()

    for row in rows:
        column_name = str(row[0]).strip().lower()
        if column_name == "location":
            return str(row[1]).strip()

    raise AssertionError(
        f"Unable to find table location for {table_identifier}"
    )


def main() -> None:
    glue = boto3.client(
        "glue",
        region_name=AWS_REGION,
    )
    s3 = boto3.client(
        "s3",
        region_name=AWS_REGION,
    )
    spark = get_spark_session("Verify Glue Catalog Layout")

    try:
        print("\nGlue database LocationUri values\n")

        for namespace, expected_location in ICEBERG_NAMESPACE_LOCATIONS.items():
            actual_location = get_database_location_uri(
                glue,
                namespace,
            )

            assert_equal(
                f"{namespace} LocationUri",
                actual_location,
                expected_location,
            )

        print("\nSpark namespaces\n")

        namespace_rows = spark.sql(
            f"SHOW NAMESPACES IN {ICEBERG_CATALOG}"
        ).collect()
        actual_namespaces = {
            row[0]
            for row in namespace_rows
        }

        for namespace in ICEBERG_NAMESPACE_LOCATIONS:
            assert_true(
                f"Spark namespace exists: {ICEBERG_CATALOG}.{namespace}",
                namespace in actual_namespaces,
            )

        print("\nSpark tables\n")

        table_rows = spark.sql(
            f"SHOW TABLES IN {ICEBERG_CATALOG}.{BRONZE_DATABASE}"
        ).collect()
        bronze_tables = {
            row["tableName"]
            for row in table_rows
        }

        assert_true(
            f"Spark table exists: {CLICKSTREAM_TABLE_IDENTIFIER}",
            CLICKSTREAM_TABLE_NAME in bronze_tables,
        )

        print("\nIceberg table location\n")

        expected_table_location = (
            f"{ICEBERG_NAMESPACE_LOCATIONS[BRONZE_DATABASE]}/"
            f"{CLICKSTREAM_TABLE_NAME}"
        )
        actual_table_location = table_location(
            spark,
            CLICKSTREAM_TABLE_IDENTIFIER,
        )

        assert_equal(
            f"{CLICKSTREAM_TABLE_IDENTIFIER} location",
            normalize_s3_uri(actual_table_location),
            normalize_s3_uri(expected_table_location),
        )

        print("\nS3 layout\n")

        table_bucket, table_prefix = s3_uri_to_bucket_prefix(
            expected_table_location
        )
        assert_true(
            f"S3 table prefix exists: s3://{table_bucket}/{table_prefix}/",
            s3_prefix_exists(
                s3,
                table_bucket,
                f"{table_prefix}/",
            ),
        )

        old_bronze_db_prefix = (
            f"{WAREHOUSE_PATH}/bronze.db"
        )
        old_bucket, old_prefix = s3_uri_to_bucket_prefix(
            old_bronze_db_prefix
        )
        assert_true(
            f"Old S3 prefix is absent: s3://{old_bucket}/{old_prefix}/",
            not s3_prefix_exists(
                s3,
                old_bucket,
                f"{old_prefix}/",
            ),
        )

        assert_equal(
            "Configured warehouse bucket",
            table_bucket,
            S3_BUCKET,
        )

    finally:
        stop_spark_session(spark)


if __name__ == "__main__":
    main()

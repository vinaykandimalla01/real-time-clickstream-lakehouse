from configs.spark.spark_session import (
    get_spark_session,
    stop_spark_session,
)
from configs.settings import (
    AWS_REGION,
    ICEBERG_CATALOG,
    ICEBERG_NAMESPACE_LOCATIONS,
)
from configs.aws.glue_catalog import set_database_location_uri

import boto3


def main() -> None:
    spark = get_spark_session("Create Namespaces")

    try:
        glue = boto3.client(
            "glue",
            region_name=AWS_REGION,
        )

        for namespace, location_uri in ICEBERG_NAMESPACE_LOCATIONS.items():
            print(f"Creating namespace: {namespace}")

            spark.sql(
                f"CREATE NAMESPACE IF NOT EXISTS {ICEBERG_CATALOG}.{namespace}"
            )

            print(
                f"Setting Glue database LocationUri: {location_uri}"
            )

            set_database_location_uri(
                glue,
                namespace,
                location_uri,
            )

        print("\nNamespaces after creation:\n")

        spark.sql(
            f"SHOW NAMESPACES IN {ICEBERG_CATALOG}"
        ).show(truncate=False)

    finally:
        stop_spark_session(spark)


if __name__ == "__main__":
    main()

"""
Generic Bronze Iceberg Table Creator.

This module creates all Bronze Iceberg tables defined
under lakehouse.bronze.schemas.
"""

from configs.spark.spark_session import (
    get_spark_session,
    stop_spark_session,
)
from configs.settings import (
    BRONZE_DATABASE,
    ICEBERG_CATALOG,
)

from lakehouse.bronze.schemas import (
    backend_server_logs_schema,
    clickstream_schema,
)


# ==========================================================
# REGISTER ALL BRONZE TABLES HERE
# ==========================================================

BRONZE_SCHEMAS = [
    clickstream_schema,
    backend_server_logs_schema,
]


# ==========================================================
# SQL HELPERS
# ==========================================================

def build_column_sql(columns):
    """
    Converts a list of tuples into SQL column definitions.
    """

    return ",\n".join(
        f"{name} {datatype}"
        for name, datatype in columns
    )


def build_partition_sql(partitions):
    """
    Builds the PARTITIONED BY clause.
    """

    if not partitions:
        return ""

    return (
        "PARTITIONED BY (\n"
        + ",\n".join(partitions)
        + "\n)"
    )


def build_properties_sql(properties):
    """
    Builds Iceberg table properties.
    """

    if not properties:
        return ""

    property_lines = [
        f"'{key}'='{value}'"
        for key, value in properties.items()
    ]

    return (
        "TBLPROPERTIES (\n"
        + ",\n".join(property_lines)
        + "\n)"
    )


def build_create_table_sql(schema):
    """
    Generates CREATE TABLE SQL.
    """

    columns_sql = build_column_sql(
        schema.COLUMNS
    )

    partition_sql = build_partition_sql(
        schema.PARTITION_BY
    )

    properties_sql = build_properties_sql(
        schema.TABLE_PROPERTIES
    )

    return f"""
CREATE TABLE IF NOT EXISTS
{schema.TABLE_IDENTIFIER}
(
{columns_sql}
)

USING ICEBERG

{partition_sql}

{properties_sql}
"""


# ==========================================================
# TABLE CREATION
# ==========================================================

def create_table(spark, schema):
    """
    Creates one Iceberg table.
    """

    print("=" * 80)

    print(
        f"Creating table: {schema.TABLE_IDENTIFIER}"
    )

    print("=" * 80)

    sql = build_create_table_sql(
        schema
    )

    spark.sql(sql)

    print("SUCCESS\n")


# ==========================================================
# MAIN
# ==========================================================

def main():

    spark = get_spark_session(
        "Create Bronze Tables"
    )

    try:

        for schema in BRONZE_SCHEMAS:

            create_table(
                spark,
                schema,
            )

        print("=" * 80)

        print("Bronze Tables")

        print("=" * 80)

        spark.sql(
            f"SHOW TABLES IN {ICEBERG_CATALOG}.{BRONZE_DATABASE}"
        ).show(
            truncate=False
        )

    finally:

        stop_spark_session(
            spark
        )


if __name__ == "__main__":
    main()

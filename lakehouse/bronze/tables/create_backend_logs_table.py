"""
Backend Server Logs Bronze Iceberg Table Creator.

This module creates the bronze.backend_server_logs
Iceberg table.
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
)
from lakehouse.bronze.tables.create_tables import (
    create_table,
)


# ==========================================================
# MAIN
# ==========================================================

def main() -> None:
    """
    Creates the Bronze backend server logs Iceberg table.
    """

    spark = get_spark_session(
        "Create Backend Logs Bronze Table"
    )

    try:

        create_table(
            spark,
            backend_server_logs_schema,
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

"""
Bronze Backend Server Logs Iceberg Table Definition.

This module contains the metadata required to create the
bronze.backend_server_logs Iceberg table.
"""

from configs.settings import (
    BRONZE_DATABASE,
    DEFAULT_COMPRESSION,
    DEFAULT_FILE_FORMAT,
    ICEBERG_CATALOG,
)

# ==========================================================
# TABLE INFORMATION
# ==========================================================

TABLE_NAME = "backend_server_logs"

TABLE_IDENTIFIER = (
    f"{ICEBERG_CATALOG}.{BRONZE_DATABASE}.{TABLE_NAME}"
)

# ==========================================================
# TABLE COLUMNS
# ==========================================================

COLUMNS = [

    # ------------------------------------------------------
    # Event Identity
    # ------------------------------------------------------

    ("event_id", "STRING"),

    # ------------------------------------------------------
    # Ingestion Metadata
    # ------------------------------------------------------

    ("ingestion_timestamp", "TIMESTAMP"),

    ("source_system", "STRING"),

    # ------------------------------------------------------
    # Raw Source Record
    # ------------------------------------------------------

    ("raw_log", "STRING"),

    # ------------------------------------------------------
    # Parsed Log Fields
    # ------------------------------------------------------

    ("log_timestamp", "TIMESTAMP"),

    ("client_ip", "STRING"),

    ("http_method", "STRING"),

    ("endpoint", "STRING"),

    ("status_code", "INT"),

    ("latency_ms", "INT"),

    ("session_id", "STRING"),

    # ------------------------------------------------------
    # Kafka Metadata
    # ------------------------------------------------------

    ("kafka_topic", "STRING"),

    ("kafka_partition", "INT"),

    ("kafka_offset", "BIGINT"),

    ("kafka_timestamp", "TIMESTAMP"),
]

# ==========================================================
# PARTITION SPECIFICATION
# ==========================================================

PARTITION_BY = [
    "days(log_timestamp)"
]

# ==========================================================
# ICEBERG TABLE PROPERTIES
# ==========================================================

TABLE_PROPERTIES = {

    "format-version": "2",

    "write.format.default": DEFAULT_FILE_FORMAT,

    "write.parquet.compression-codec": DEFAULT_COMPRESSION,

    "write.target-file-size-bytes": "134217728",

    "write.metadata.delete-after-commit.enabled": "true",

    "write.metadata.previous-versions-max": "20",
}

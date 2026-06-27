"""
Bronze Clickstream Iceberg Table Definition.

This module contains the metadata required to create the
bronze.clickstream_events Iceberg table.
"""

from configs.settings import (
    BRONZE_DATABASE,
    ICEBERG_CATALOG,
    DEFAULT_FILE_FORMAT,
    DEFAULT_COMPRESSION,
)

# ==========================================================
# TABLE INFORMATION
# ==========================================================

TABLE_NAME = "clickstream_events"

TABLE_IDENTIFIER = (
    f"{ICEBERG_CATALOG}.{BRONZE_DATABASE}.{TABLE_NAME}"
)

# ==========================================================
# TABLE COLUMNS
# ==========================================================

COLUMNS = [

    # ------------------------------------------------------
    # Business Identifiers
    # ------------------------------------------------------

    ("tenant_id", "STRING"),

    ("event_id", "STRING"),

    ("session_id", "STRING"),

    ("user_id", "STRING"),

    # ------------------------------------------------------
    # Event Metadata
    # ------------------------------------------------------

    ("event_type", "STRING"),

    ("page_type", "STRING"),

    ("product_id", "STRING"),

    ("event_timestamp", "TIMESTAMP"),

    # ------------------------------------------------------
    # Session Context
    # ------------------------------------------------------

    (
        "device_info",
        """
STRUCT<
    os: STRING,
    browser: STRING,
    network_type: STRING
>
""".strip(),
    ),

    (
        "geo_info",
        """
STRUCT<
    country: STRING,
    city: STRING
>
""".strip(),
    ),

    ("traffic_source", "STRING"),

    ("user_segment", "STRING"),

    ("ab_test_group", "STRING"),

    # ------------------------------------------------------
    # Raw Event Payload
    # ------------------------------------------------------

    ("payload", "STRING"),

    # ------------------------------------------------------
    # Ingestion Metadata
    # ------------------------------------------------------

    ("ingestion_timestamp", "TIMESTAMP"),

    ("source_system", "STRING"),

    ("kafka_topic", "STRING"),

    ("kafka_partition", "INT"),

    ("kafka_offset", "BIGINT"),
]

# ==========================================================
# PARTITION SPECIFICATION
# ==========================================================

PARTITION_BY = [
    "days(event_timestamp)"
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

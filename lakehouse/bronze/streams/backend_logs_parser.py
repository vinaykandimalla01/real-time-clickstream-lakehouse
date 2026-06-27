"""
Backend Server Logs Parser.

Parses raw Kafka log messages into the Bronze backend
server logs schema while preserving the complete source log.
"""

from pyspark.sql import DataFrame

from pyspark.sql.functions import (
    col,
    regexp_extract,
    sha2,
    to_timestamp,
    when,
)

# ==========================================================
# LOG PARSING
# ==========================================================

LOG_PATTERN = (
    r"^(\S+)\s+"
    r"(\S+)\s+"
    r"\"([A-Z]+)\s+([^\"]+)\"\s+"
    r"(\d{3})\s+"
    r"(\d+)ms\s+"
    r"(\S+)$"
)

TIMESTAMP_FORMAT = "yyyy-MM-dd'T'HH:mm:ss'Z'"


# ==========================================================
# PARSER
# ==========================================================

def parse_backend_server_logs(
    dataframe: DataFrame,
) -> DataFrame:
    """
    Parses backend server log lines into the Bronze schema.

    The raw Kafka value is always preserved in raw_log. The event_id
    is a deterministic SHA-256 hash of raw_log so replayed records
    receive the same identifier. Fields that cannot be parsed remain
    null, allowing malformed records to continue into Bronze without
    source data loss.
    """

    raw_log = col("value").cast("string")
    parsed = (

        dataframe

        .select(

            col("topic"),

            col("partition"),

            col("offset"),

            col("timestamp"),

            raw_log.alias("raw_log"),
        )

        .withColumn(
            "event_id",
            sha2(
                col("raw_log"),
                256,
            ),
        )

        .withColumn(
            "log_timestamp_raw",
            regexp_extract(
                col("raw_log"),
                LOG_PATTERN,
                1,
            ),
        )

        .withColumn(
            "log_timestamp",
            to_timestamp(
                col("log_timestamp_raw"),
                TIMESTAMP_FORMAT,
            ),
        )

        .withColumn(
            "client_ip",
            when(
                regexp_extract(
                    col("raw_log"),
                    LOG_PATTERN,
                    2,
                ) != "",
                regexp_extract(
                    col("raw_log"),
                    LOG_PATTERN,
                    2,
                ),
            ),
        )

        .withColumn(
            "http_method",
            when(
                regexp_extract(
                    col("raw_log"),
                    LOG_PATTERN,
                    3,
                ) != "",
                regexp_extract(
                    col("raw_log"),
                    LOG_PATTERN,
                    3,
                ),
            ),
        )

        .withColumn(
            "endpoint",
            when(
                regexp_extract(
                    col("raw_log"),
                    LOG_PATTERN,
                    4,
                ) != "",
                regexp_extract(
                    col("raw_log"),
                    LOG_PATTERN,
                    4,
                ),
            ),
        )

        .withColumn(
            "status_code",
            when(
                regexp_extract(
                    col("raw_log"),
                    LOG_PATTERN,
                    5,
                ) != "",
                regexp_extract(
                    col("raw_log"),
                    LOG_PATTERN,
                    5,
                ).cast("int"),
            ),
        )

        .withColumn(
            "latency_ms",
            when(
                regexp_extract(
                    col("raw_log"),
                    LOG_PATTERN,
                    6,
                ) != "",
                regexp_extract(
                    col("raw_log"),
                    LOG_PATTERN,
                    6,
                ).cast("int"),
            ),
        )

        .withColumn(
            "session_id",
            when(
                regexp_extract(
                    col("raw_log"),
                    LOG_PATTERN,
                    7,
                ) != "",
                regexp_extract(
                    col("raw_log"),
                    LOG_PATTERN,
                    7,
                ),
            ),
        )

        .drop(
            "log_timestamp_raw",
        )

    )

    return parsed

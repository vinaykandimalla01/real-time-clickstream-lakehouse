"""
Backend Server Logs Kafka Stream Reader.

Responsible for creating the Spark Structured Streaming
source that continuously consumes backend server logs
from Kafka.
"""

from pyspark.sql import DataFrame
from pyspark.sql import SparkSession

from lakehouse.bronze.streams.kafka_reader import (
    read_backend_logs_stream,
)


# ==========================================================
# BACKEND LOGS STREAM READER
# ==========================================================

def read_backend_server_logs_stream(
    spark: SparkSession,
) -> DataFrame:
    """
    Creates a Spark Structured Streaming DataFrame
    from the Backend Server Logs Kafka topic.
    """

    return read_backend_logs_stream(
        spark,
    )

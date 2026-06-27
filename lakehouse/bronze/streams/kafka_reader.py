"""
Kafka Stream Reader.

Responsible for creating the Spark Structured Streaming
source that continuously consumes clickstream events
from Kafka.
"""

from pyspark.sql import DataFrame
from pyspark.sql import SparkSession

from configs.settings import (
    BACKEND_LOGS_TOPIC,
    CLICKSTREAM_TOPIC,
    FAIL_ON_DATA_LOSS,
    KAFKA_BOOTSTRAP_SERVERS,
    STARTING_OFFSETS,
)

# ==========================================================
# KAFKA OPTIONS
# ==========================================================

def kafka_options(
    topic: str,
) -> dict[str, str]:
    """
    Builds Spark Kafka source options for a single topic.
    """

    return {

        "kafka.bootstrap.servers":
            KAFKA_BOOTSTRAP_SERVERS,

        "subscribe":
            topic,

        "startingOffsets":
            STARTING_OFFSETS,

        "failOnDataLoss":
            FAIL_ON_DATA_LOSS,
    }


# ==========================================================
# GENERIC KAFKA STREAM READER
# ==========================================================

def read_kafka_stream(
    spark: SparkSession,
    topic: str,
) -> DataFrame:
    """
    Creates a Spark Structured Streaming DataFrame
    from a Kafka topic.
    """

    reader = (
        spark.readStream
        .format("kafka")
    )

    for option, value in kafka_options(topic).items():

        reader = reader.option(
            option,
            value,
        )

    dataframe = reader.load()

    return dataframe


# ==========================================================
# KAFKA STREAM READER
# ==========================================================

def read_clickstream_stream(
    spark: SparkSession,
) -> DataFrame:
    """
    Creates a Spark Structured Streaming DataFrame
    from the Clickstream Kafka topic.

    Returns
    -------
    DataFrame
        Raw Kafka streaming DataFrame.

    Kafka Schema
    ------------
    key
    value
    topic
    partition
    offset
    timestamp
    timestampType
    """

    return read_kafka_stream(
        spark,
        CLICKSTREAM_TOPIC,
    )


def read_backend_logs_stream(
    spark: SparkSession,
) -> DataFrame:
    """
    Creates a Spark Structured Streaming DataFrame
    from the Backend Server Logs Kafka topic.
    """

    return read_kafka_stream(
        spark,
        BACKEND_LOGS_TOPIC,
    )

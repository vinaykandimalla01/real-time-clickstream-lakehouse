"""
Reusable Kafka Stream Reader for the
Real-Time Clickstream Analytics &
Financial Reconciliation Lakehouse.

Responsibilities
----------------
- Connect to Kafka
- Create Spark Structured Streaming DataFrames
- Return raw Kafka streams

This module DOES NOT:
- Parse JSON
- Apply schemas
- Write to Iceberg

Those responsibilities belong to other modules.
"""

import logging

from pyspark.sql import DataFrame

from configs.settings import (
    KAFKA_BOOTSTRAP_SERVERS,
    STARTING_OFFSETS,
    FAIL_ON_DATA_LOSS,
    CLICKSTREAM_TOPIC,
    SERVER_LOG_TOPIC
)

from configs.spark.spark_session import (
    get_spark_session
)

# ==========================================================
# LOGGER
# ==========================================================

logger = logging.getLogger(__name__)


# ==========================================================
# GENERIC KAFKA STREAM
# ==========================================================

def create_kafka_stream(
    topic: str
) -> DataFrame:
    """
    Create a Spark Structured Streaming DataFrame
    for the specified Kafka topic.

    Parameters
    ----------
    topic : str
        Kafka topic name.

    Returns
    -------
    DataFrame
        Raw Spark streaming DataFrame.

    Raises
    ------
    ValueError
        If topic is empty.
    """

    if not topic:

        raise ValueError(
            "Kafka topic cannot be empty."
        )

    logger.info(
        f"Creating Kafka stream for topic: {topic}"
    )

    spark = get_spark_session()

    kafka_stream = (

        spark.readStream

        .format("kafka")

        .option(
            "kafka.bootstrap.servers",
            KAFKA_BOOTSTRAP_SERVERS
        )

        .option(
            "subscribe",
            topic
        )

        .option(
            "startingOffsets",
            STARTING_OFFSETS
        )

        .option(
            "failOnDataLoss",
            FAIL_ON_DATA_LOSS
        )

        .load()

    )

    logger.info(
        f"Kafka stream initialized for topic: {topic}"
    )

    return kafka_stream


# ==========================================================
# CLICKSTREAM STREAM
# ==========================================================

def create_clickstream_stream() -> DataFrame:
    """
    Create streaming DataFrame for
    Clickstream events.
    """

    return create_kafka_stream(
        CLICKSTREAM_TOPIC
    )


# ==========================================================
# SERVER LOG STREAM
# ==========================================================

def create_server_log_stream() -> DataFrame:
    """
    Create streaming DataFrame for
    Backend Server Logs.
    """

    return create_kafka_stream(
        SERVER_LOG_TOPIC
    )
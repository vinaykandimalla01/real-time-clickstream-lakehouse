"""
Bronze Clickstream Streaming Job.

Orchestrates the production Bronze ingestion pipeline:

Kafka
    -> Spark Structured Streaming
    -> JSON parsing
    -> Bronze metadata enrichment
    -> Iceberg Bronze table
"""

import logging

from pyspark.sql import SparkSession
from pyspark.sql.streaming import StreamingQuery

from configs.spark.spark_session import (
    get_spark_session,
    stop_spark_session,
)
from lakehouse.bronze.schemas.clickstream_schema import (
    TABLE_IDENTIFIER,
)
from lakehouse.bronze.streams.iceberg_writer import (
    write_to_bronze,
)
from lakehouse.bronze.streams.kafka_reader import (
    read_clickstream_stream,
)
from lakehouse.bronze.streams.metadata import (
    CLICKSTREAM_SOURCE,
    add_bronze_metadata,
)
from lakehouse.bronze.streams.parser import (
    parse_clickstream_events,
)


# ==========================================================
# LOGGING
# ==========================================================

LOGGER = logging.getLogger(__name__)


# ==========================================================
# STREAMING PIPELINE
# ==========================================================

def build_clickstream_query(
    spark: SparkSession,
) -> StreamingQuery:
    """
    Builds and starts the Bronze clickstream streaming query.

    Parameters
    ----------
    spark
        SparkSession configured for Iceberg, AWS Glue Catalog,
        Amazon S3, and Kafka.

    Returns
    -------
    StreamingQuery
        Active Spark Structured Streaming query writing to the
        Bronze Iceberg clickstream table.
    """

    kafka_dataframe = read_clickstream_stream(
        spark,
    )

    parsed_dataframe = parse_clickstream_events(
        kafka_dataframe,
    )

    bronze_dataframe = add_bronze_metadata(
        parsed_dataframe,
        CLICKSTREAM_SOURCE,
    )

    return write_to_bronze(
        bronze_dataframe,
    )


def run_clickstream_stream() -> None:
    """
    Runs the Bronze clickstream streaming job until termination.

    The SparkSession is always stopped during shutdown, including
    normal termination, keyboard interruption, and unexpected errors.
    """

    spark = get_spark_session(
        "Bronze Clickstream Stream"
    )

    query: StreamingQuery | None = None

    try:
        LOGGER.info(
            "Starting Bronze clickstream stream for table %s",
            TABLE_IDENTIFIER,
        )

        query = build_clickstream_query(
            spark,
        )

        LOGGER.info(
            "Bronze clickstream stream started: %s",
            query.id,
        )

        query.awaitTermination()

    except KeyboardInterrupt:
        LOGGER.info(
            "Bronze clickstream stream interrupted by user."
        )

    except Exception:
        LOGGER.exception(
            "Bronze clickstream stream failed."
        )
        raise

    finally:
        if query is not None and query.isActive:
            LOGGER.info(
                "Stopping Bronze clickstream streaming query."
            )
            query.stop()

        stop_spark_session(
            spark,
        )

        LOGGER.info(
            "SparkSession stopped for Bronze clickstream stream."
        )


# ==========================================================
# MAIN
# ==========================================================

def main() -> None:
    """
    Entry point for the Bronze clickstream streaming job.
    """

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s - %(message)s",
    )

    run_clickstream_stream()


if __name__ == "__main__":
    main()

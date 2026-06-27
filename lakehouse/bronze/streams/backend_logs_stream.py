"""
Bronze Backend Server Logs Streaming Job.

Orchestrates the production Bronze ingestion pipeline:

Kafka
    -> Spark Structured Streaming
    -> Log parsing
    -> Bronze metadata enrichment
    -> Iceberg Bronze table
"""

import logging

from pyspark.sql import SparkSession
from pyspark.sql.streaming import StreamingQuery

from configs.settings import (
    BACKEND_LOGS_CHECKPOINT_PATH,
)
from configs.spark.spark_session import (
    get_spark_session,
    stop_spark_session,
)
from lakehouse.bronze.schemas.backend_server_logs_schema import (
    COLUMNS,
    TABLE_IDENTIFIER,
)
from lakehouse.bronze.streams.backend_logs_kafka_reader import (
    read_backend_server_logs_stream,
)
from lakehouse.bronze.streams.backend_logs_parser import (
    parse_backend_server_logs,
)
from lakehouse.bronze.streams.iceberg_writer import (
    write_to_iceberg,
)
from lakehouse.bronze.streams.metadata import (
    BACKEND_LOGS_SOURCE,
    add_bronze_metadata,
)


# ==========================================================
# LOGGING
# ==========================================================

LOGGER = logging.getLogger(__name__)


# ==========================================================
# STREAMING PIPELINE
# ==========================================================

def build_backend_logs_query(
    spark: SparkSession,
) -> StreamingQuery:
    """
    Builds and starts the Bronze backend logs streaming query.

    Parameters
    ----------
    spark
        SparkSession configured for Iceberg, AWS Glue Catalog,
        Amazon S3, and Kafka.

    Returns
    -------
    StreamingQuery
        Active Spark Structured Streaming query writing to the
        Bronze Iceberg backend logs table.
    """

    kafka_dataframe = read_backend_server_logs_stream(
        spark,
    )

    parsed_dataframe = parse_backend_server_logs(
        kafka_dataframe,
    )

    bronze_dataframe = add_bronze_metadata(
        parsed_dataframe,
        BACKEND_LOGS_SOURCE,
        COLUMNS,
        include_kafka_timestamp=True,
    )

    return write_to_iceberg(
        bronze_dataframe,
        TABLE_IDENTIFIER,
        BACKEND_LOGS_CHECKPOINT_PATH,
    )


def run_backend_logs_stream() -> None:
    """
    Runs the Bronze backend logs streaming job until termination.

    The SparkSession is always stopped during shutdown, including
    normal termination, keyboard interruption, and unexpected errors.
    """

    spark = get_spark_session(
        "Bronze Backend Logs Stream"
    )

    query: StreamingQuery | None = None

    try:
        LOGGER.info(
            "Starting Bronze backend logs stream for table %s",
            TABLE_IDENTIFIER,
        )

        query = build_backend_logs_query(
            spark,
        )

        LOGGER.info(
            "Bronze backend logs stream started: %s",
            query.id,
        )

        query.awaitTermination()

    except KeyboardInterrupt:
        LOGGER.info(
            "Bronze backend logs stream interrupted by user."
        )

    except Exception:
        LOGGER.exception(
            "Bronze backend logs stream failed."
        )
        raise

    finally:
        if query is not None and query.isActive:
            LOGGER.info(
                "Stopping Bronze backend logs streaming query."
            )
            query.stop()

        stop_spark_session(
            spark,
        )

        LOGGER.info(
            "SparkSession stopped for Bronze backend logs stream."
        )


# ==========================================================
# MAIN
# ==========================================================

def main() -> None:
    """
    Entry point for the Bronze backend logs streaming job.
    """

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s - %(message)s",
    )

    run_backend_logs_stream()


if __name__ == "__main__":
    main()

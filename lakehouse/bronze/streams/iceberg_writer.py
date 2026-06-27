"""
Iceberg Streaming Writer.

Responsible for writing the Bronze streaming
DataFrame into the Iceberg table.
"""

import logging

from pyspark.sql import DataFrame
from pyspark.sql.streaming import StreamingQuery

from configs.settings import (
    BRONZE_CHECKPOINT_PATH,
)

from lakehouse.bronze.schemas.clickstream_schema import (
    TABLE_IDENTIFIER,
)

# ==========================================================
# LOGGING
# ==========================================================

LOGGER = logging.getLogger(__name__)


# ==========================================================
# ICEBERG WRITER
# ==========================================================

def write_to_iceberg(
    dataframe: DataFrame,
    table_identifier: str,
    checkpoint_path: str,
) -> StreamingQuery:
    """
    Writes a streaming DataFrame into an Iceberg table.
    """

    if not checkpoint_path:
        raise ValueError(
            "checkpoint_path is not configured."
        )

    LOGGER.info(
        "Writing stream to Iceberg table '%s'.",
        table_identifier,
    )

    LOGGER.info(
        "Checkpoint Location: %s",
        checkpoint_path,
    )

    query = (

        dataframe.writeStream

        .outputMode("append")

        .trigger(
            processingTime="10 seconds",
        )

        .format("iceberg")

        .option(
            "checkpointLocation",
            checkpoint_path,
        )

        .toTable(
            table_identifier,
        )

    )

    return query


def write_to_bronze(
    dataframe: DataFrame,
) -> StreamingQuery:
    """
    Writes a streaming DataFrame into the Bronze
    Clickstream Iceberg table.
    """

    return write_to_iceberg(
        dataframe,
        TABLE_IDENTIFIER,
        BRONZE_CHECKPOINT_PATH,
    )

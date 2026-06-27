"""
Bronze Metadata Enrichment.

Adds standard ingestion metadata required for all
Bronze Iceberg tables.
"""

from pyspark.sql import DataFrame

from pyspark.sql.functions import (
    col,
    current_timestamp,
    lit,
)

from configs.settings import (
    BACKEND_LOGS_SOURCE_SYSTEM,
    CLICKSTREAM_SOURCE_SYSTEM,
)
from lakehouse.bronze.schemas.clickstream_schema import (
    COLUMNS as CLICKSTREAM_COLUMNS,
)

# ==========================================================
# SOURCE SYSTEMS
# ==========================================================

CLICKSTREAM_SOURCE = CLICKSTREAM_SOURCE_SYSTEM

BACKEND_LOGS_SOURCE = BACKEND_LOGS_SOURCE_SYSTEM


# ==========================================================
# METADATA ENRICHMENT
# ==========================================================

def add_bronze_metadata(
    dataframe: DataFrame,
    source_system: str,
    columns: list[tuple[str, str]] | None = None,
    include_kafka_timestamp: bool = False,
) -> DataFrame:
    """
    Adds Bronze ingestion metadata and aligns columns to the
    target Bronze Iceberg table schema.

    Columns Added
    -------------
    ingestion_timestamp
    source_system
    kafka_topic
    kafka_partition
    kafka_offset
    kafka_timestamp, when requested
    """

    target_columns = (
        columns
        if columns is not None
        else CLICKSTREAM_COLUMNS
    )

    bronze_columns = [
        column_name
        for column_name, _ in target_columns
    ]

    enriched = (

        dataframe

        .withColumn(
            "ingestion_timestamp",
            current_timestamp(),
        )

        .withColumn(
            "source_system",
            lit(source_system),
        )

        .withColumn(
            "kafka_topic",
            col("topic"),
        )

        .withColumn(
            "kafka_partition",
            col("partition"),
        )

        .withColumn(
            "kafka_offset",
            col("offset"),
        )
    )

    if include_kafka_timestamp:
        enriched = enriched.withColumn(
            "kafka_timestamp",
            col("timestamp"),
        )

    return (
        enriched
        .select(
            *bronze_columns
        )
    )

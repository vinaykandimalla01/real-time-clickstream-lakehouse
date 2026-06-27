"""
Generic JSON Parser for the
Real-Time Clickstream Analytics &
Financial Reconciliation Lakehouse.

Responsibilities
----------------
- Convert Kafka binary payload to JSON string
- Parse JSON using a Spark StructType schema
- Flatten the parsed JSON structure

This module DOES NOT:
- Read Kafka
- Write Iceberg tables
- Apply business transformations
"""

import logging

from pyspark.sql import DataFrame
from pyspark.sql.functions import (
    col,
    from_json
)
from pyspark.sql.types import StructType

# ==========================================================
# LOGGER
# ==========================================================

logger = logging.getLogger(__name__)


# ==========================================================
# GENERIC JSON PARSER
# ==========================================================

def parse_json_stream(
    dataframe: DataFrame,
    schema: StructType
) -> DataFrame:
    """
    Parse Kafka JSON messages into a structured
    Spark DataFrame.

    Parameters
    ----------
    dataframe : DataFrame
        Raw Kafka streaming DataFrame.

    schema : StructType
        Spark schema describing the JSON payload.

    Returns
    -------
    DataFrame
        Parsed Spark DataFrame.
    """

    logger.info(
        "Parsing Kafka JSON stream..."
    )

    parsed_dataframe = (

        dataframe

        # ------------------------------------------
        # Convert binary Kafka value → String
        # ------------------------------------------

        .select(

            from_json(
                col("value").cast("string"),
                schema
            ).alias("data")

        )

        # ------------------------------------------
        # Flatten JSON
        # ------------------------------------------

        .select(
            "data.*"
        )

    )

    logger.info(
        "Kafka JSON parsing completed."
    )

    return parsed_dataframe


# ==========================================================
# VALIDATION
# ==========================================================

def validate_stream(
    dataframe: DataFrame
) -> DataFrame:
    """
    Validate that the DataFrame
    is a Spark Structured Streaming DataFrame.

    Parameters
    ----------
    dataframe : DataFrame

    Returns
    -------
    DataFrame

    Raises
    ------
    ValueError
        If DataFrame is not streaming.
    """

    if not dataframe.isStreaming:

        raise ValueError(
            "Expected a Spark Structured Streaming DataFrame."
        )

    return dataframe
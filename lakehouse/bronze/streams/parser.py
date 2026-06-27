"""
Clickstream JSON Parser.

Parses raw Kafka JSON messages into the Bronze
Iceberg schema.
"""

from pyspark.sql import DataFrame

from pyspark.sql.functions import (
    col,
    from_json,
    get_json_object,
)

from pyspark.sql.types import (
    StructField,
    StructType,
    StringType,
    TimestampType,
)

# ==========================================================
# NESTED SCHEMAS
# ==========================================================

DEVICE_INFO_SCHEMA = StructType(
    [
        StructField("os", StringType(), True),
        StructField("browser", StringType(), True),
        StructField("network_type", StringType(), True),
    ]
)

GEO_INFO_SCHEMA = StructType(
    [
        StructField("country", StringType(), True),
        StructField("city", StringType(), True),
    ]
)

# ==========================================================
# CLICKSTREAM EVENT SCHEMA
# ==========================================================

CLICKSTREAM_SCHEMA = StructType(
    [

        StructField("tenant_id", StringType(), True),

        StructField("event_id", StringType(), True),

        StructField("session_id", StringType(), True),

        StructField("user_id", StringType(), True),

        StructField("event_type", StringType(), True),

        StructField("page_type", StringType(), True),

        StructField("product_id", StringType(), True),

        StructField("event_timestamp", TimestampType(), True),

        StructField(
            "device_info",
            DEVICE_INFO_SCHEMA,
            True,
        ),

        StructField(
            "geo_info",
            GEO_INFO_SCHEMA,
            True,
        ),

        StructField(
            "traffic_source",
            StringType(),
            True,
        ),

        StructField(
            "user_segment",
            StringType(),
            True,
        ),

        StructField(
            "ab_test_group",
            StringType(),
            True,
        ),

    ]
)

# ==========================================================
# PARSER
# ==========================================================

def parse_clickstream_events(
    dataframe: DataFrame,
) -> DataFrame:
    """
    Parses Kafka JSON messages into the Bronze schema.
    """

    parsed = (

        dataframe

        .select(

            col("topic"),

            col("partition"),

            col("offset"),

            from_json(
                col("value").cast("string"),
                CLICKSTREAM_SCHEMA,
            ).alias("event"),

            get_json_object(
                col("value").cast("string"),
                "$.payload",
            ).alias("payload"),
        )

        .select(

            "topic",

            "partition",

            "offset",

            "event.*",

            "payload",
        )

    )

    return parsed

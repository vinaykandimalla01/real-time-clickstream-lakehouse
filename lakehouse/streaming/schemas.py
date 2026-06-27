from pyspark.sql.types import (
    StructType,
    StructField,
    StringType,
    IntegerType,
    DoubleType,
    BooleanType,
)

# ==========================================================
# DEVICE INFO SCHEMA
# ==========================================================

DEVICE_INFO_SCHEMA = StructType([
    StructField("os", StringType(), True),
    StructField("browser", StringType(), True),
    StructField("network_type", StringType(), True),
])

# ==========================================================
# GEO INFO SCHEMA
# ==========================================================

GEO_INFO_SCHEMA = StructType([
    StructField("country", StringType(), True),
    StructField("city", StringType(), True),
])

# ==========================================================
# CLICKSTREAM PAYLOAD SCHEMA
# ==========================================================

CLICKSTREAM_PAYLOAD_SCHEMA = StructType([

    # ---------- Page View ----------

    StructField("referrer", StringType(), True),
    StructField("campaign", StringType(), True),
    StructField("search_query", StringType(), True),

    # ---------- Product ----------

    StructField("product_name", StringType(), True),
    StructField("category", StringType(), True),
    StructField("subcategory", StringType(), True),
    StructField("brand", StringType(), True),

    StructField("current_price", DoubleType(), True),
    StructField("currency", StringType(), True),
    StructField("product_status", StringType(), True),

    StructField("inventory_quantity", IntegerType(), True),
    StructField("in_stock", BooleanType(), True),

    # ---------- Cart ----------

    StructField("quantity", IntegerType(), True),
    StructField("unit_price", DoubleType(), True),
    StructField("cart_total", DoubleType(), True),

    # ---------- Purchase ----------

    StructField("order_id", StringType(), True),
    StructField("transaction_amount", DoubleType(), True),
    StructField("payment_method", StringType(), True),
])

# ==========================================================
# CLICKSTREAM EVENT SCHEMA
# ==========================================================

CLICKSTREAM_SCHEMA = StructType([

    StructField("tenant_id", StringType(), False),
    StructField("event_id", StringType(), False),
    StructField("session_id", StringType(), False),
    StructField("user_id", StringType(), False),

    StructField("event_type", StringType(), False),
    StructField("page_type", StringType(), True),

    StructField("product_id", StringType(), True),

    StructField("event_timestamp", StringType(), False),

    StructField(
        "device_info",
        DEVICE_INFO_SCHEMA,
        True
    ),

    StructField(
        "geo_info",
        GEO_INFO_SCHEMA,
        True
    ),

    StructField("traffic_source", StringType(), True),
    StructField("user_segment", StringType(), True),
    StructField("ab_test_group", StringType(), True),

    StructField("dwell_time_ms", IntegerType(), True),

    StructField(
        "payload",
        CLICKSTREAM_PAYLOAD_SCHEMA,
        True
    ),
])
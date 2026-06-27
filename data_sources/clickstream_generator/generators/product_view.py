import random
import uuid
from datetime import datetime, timezone

from data_sources.clickstream_generator.loaders.product_loader import (
    load_products
)


# ==========================================================
# LOAD PRODUCT CATALOG
# ==========================================================

PRODUCT_CATALOG = load_products()


# ==========================================================
# HELPERS
# ==========================================================

def generate_timestamp():
    """
    Generates ISO-8601 UTC timestamp.
    """

    return (
        datetime.now(timezone.utc)
        .isoformat(timespec="milliseconds")
        .replace("+00:00", "Z")
    )


# ==========================================================
# PRODUCT VIEW GENERATOR
# ==========================================================

def generate_product_view(session):
    """
    Generates a realistic Product View event.
    """

    product = random.choice(
        PRODUCT_CATALOG
    )

    inventory_quantity = int(
        product["inventory_quantity"]
    )

    return {

        # ==================================================
        # GLOBAL ENVELOPE
        # ==================================================

        "tenant_id":
            session["tenant_id"],

        "event_id":
            str(uuid.uuid4()),

        "session_id":
            session["session_id"],

        "user_id":
            session["user_id"],

        "event_type":
            "product_view",

        "page_type":
            "product_detail",

        "product_id":
            product["product_id"],

        "event_timestamp":
            generate_timestamp(),

        # ==================================================
        # SESSION CONTEXT
        # ==================================================

        "device_info":
            session["device_info"],

        "geo_info":
            session["geo_info"],

        "traffic_source":
            session["traffic_source"],

        "user_segment":
            session["user_segment"],

        "ab_test_group":
            session["ab_test_group"],

        # ==================================================
        # PRODUCT PAYLOAD
        # ==================================================

        "payload": {

            "product_name":
                product["product_name"],

            "category":
                product["category"],

            "subcategory":
                product["subcategory"],

            "brand":
                product["brand"],

            "current_price":
                float(product["price"]),

            "currency":
                product["currency"],

            "product_status":
                product["product_status"],

            "inventory_quantity":
                inventory_quantity,

            "in_stock":
                inventory_quantity > 0
        }
    }
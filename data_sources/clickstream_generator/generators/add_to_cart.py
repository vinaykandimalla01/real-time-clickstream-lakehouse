import random
import uuid
from datetime import datetime, timezone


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
# ADD TO CART GENERATOR
# ==========================================================

def generate_add_to_cart(product_view_event):
    """
    Generates an Add-To-Cart event
    from a Product View event.
    """

    unit_price = product_view_event["payload"][
        "current_price"
    ]

    quantity = random.randint(
        1,
        3
    )

    cart_total = round(
        unit_price * quantity,
        2
    )

    return {

        # ==========================================
        # GLOBAL ENVELOPE
        # ==========================================

        "tenant_id":
            product_view_event["tenant_id"],

        "event_id":
            str(uuid.uuid4()),

        "session_id":
            product_view_event["session_id"],

        "user_id":
            product_view_event["user_id"],

        "event_type":
            "add_to_cart",

        "page_type":
            "product_detail",

        "product_id":
            product_view_event["product_id"],

        "event_timestamp":
            generate_timestamp(),

        # ==========================================
        # SESSION CONTEXT
        # ==========================================

        "device_info":
            product_view_event[
                "device_info"
            ],

        "geo_info":
            product_view_event[
                "geo_info"
            ],

        "traffic_source":
            product_view_event[
                "traffic_source"
            ],

        "user_segment":
            product_view_event[
                "user_segment"
            ],

        "ab_test_group":
            product_view_event[
                "ab_test_group"
            ],

        # ==========================================
        # ADD TO CART PAYLOAD
        # ==========================================

        "payload": {

            "product_name":
                product_view_event[
                    "payload"
                ][
                    "product_name"
                ],

            "category":
                product_view_event[
                    "payload"
                ][
                    "category"
                ],

            "subcategory":
                product_view_event[
                    "payload"
                ][
                    "subcategory"
                ],

            "brand":
                product_view_event[
                    "payload"
                ][
                    "brand"
                ],

            "product_status":
                product_view_event[
                    "payload"
                ][
                    "product_status"
                ],

            "currency":
                product_view_event[
                    "payload"
                ][
                    "currency"
                ],

            "quantity":
                quantity,

            "unit_price":
                unit_price,

            "cart_total":
                cart_total
        }
    }
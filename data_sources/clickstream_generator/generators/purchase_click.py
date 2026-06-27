import random
import uuid
from datetime import datetime, timezone


# ==========================================================
# PAYMENT METHODS
# ==========================================================

PAYMENT_METHODS = [
    "credit_card",
    "debit_card",
    "paypal",
    "apple_pay",
    "google_pay",
    "stripe"
]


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


def generate_order_id():
    """
    Generates enterprise-grade order IDs.
    """

    date_part = datetime.now().strftime(
        "%Y%m%d"
    )

    unique_part = (
        uuid.uuid4()
        .hex[:8]
        .upper()
    )

    return (
        f"ORD-{date_part}-{unique_part}"
    )


# ==========================================================
# PURCHASE CLICK GENERATOR
# ==========================================================

def generate_purchase_click(
    add_to_cart_event
):
    """
    Generates a Purchase Click event
    from an Add-To-Cart event.
    """

    return {

        # ==========================================
        # GLOBAL ENVELOPE
        # ==========================================

        "tenant_id":
            add_to_cart_event["tenant_id"],

        "event_id":
            str(uuid.uuid4()),

        "session_id":
            add_to_cart_event["session_id"],

        "user_id":
            add_to_cart_event["user_id"],

        "event_type":
            "purchase_click",

        "page_type":
            "checkout",

        "product_id":
            add_to_cart_event["product_id"],

        "event_timestamp":
            generate_timestamp(),

        # ==========================================
        # SESSION CONTEXT
        # ==========================================

        "device_info":
            add_to_cart_event[
                "device_info"
            ],

        "geo_info":
            add_to_cart_event[
                "geo_info"
            ],

        "traffic_source":
            add_to_cart_event[
                "traffic_source"
            ],

        "user_segment":
            add_to_cart_event[
                "user_segment"
            ],

        "ab_test_group":
            add_to_cart_event[
                "ab_test_group"
            ],

        # ==========================================
        # PURCHASE PAYLOAD
        # ==========================================

        "payload": {

            "order_id":
                generate_order_id(),

            "product_name":
                add_to_cart_event[
                    "payload"
                ][
                    "product_name"
                ],

            "category":
                add_to_cart_event[
                    "payload"
                ][
                    "category"
                ],

            "subcategory":
                add_to_cart_event[
                    "payload"
                ][
                    "subcategory"
                ],

            "brand":
                add_to_cart_event[
                    "payload"
                ][
                    "brand"
                ],

            "product_status":
                add_to_cart_event[
                    "payload"
                ][
                    "product_status"
                ],

            "quantity":
                add_to_cart_event[
                    "payload"
                ][
                    "quantity"
                ],

            "unit_price":
                add_to_cart_event[
                    "payload"
                ][
                    "unit_price"
                ],

            "transaction_amount":
                add_to_cart_event[
                    "payload"
                ][
                    "cart_total"
                ],

            "currency":
                add_to_cart_event[
                    "payload"
                ][
                    "currency"
                ],

            "payment_method":
                random.choice(
                    PAYMENT_METHODS
                )
        }
    }
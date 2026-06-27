import logging


logger = logging.getLogger(__name__)


def generate_order_from_purchase(
    purchase_click_event
):
    """
    Convert Purchase Click event
    into PostgreSQL order record.
    """

    payload = purchase_click_event[
        "payload"
    ]

    return {

        "order_id":
            payload["order_id"],

        "user_id":
            purchase_click_event[
                "user_id"
            ],

        "product_id":
            purchase_click_event[
                "product_id"
            ],

        "order_amount":
            payload[
                "transaction_amount"
            ],

        "payment_status":
            "SUCCESS",

        "created_at":
            purchase_click_event[
                "event_timestamp"
            ]
    }
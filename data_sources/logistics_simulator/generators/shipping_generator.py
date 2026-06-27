import random
import uuid

from datetime import (
    datetime,
    timedelta
)


# ==========================================================
# CARRIER DISTRIBUTION
# ==========================================================

CARRIER_DISTRIBUTION = {
    "FedEx": 0.30,
    "UPS": 0.25,
    "Delhivery": 0.25,
    "DHL": 0.20
}


# ==========================================================
# SERVICE TYPE DISTRIBUTION
# ==========================================================

SERVICE_TYPE_DISTRIBUTION = {
    "Express Delivery": 0.70,
    "Standard Ground": 0.30
}


# ==========================================================
# FULFILLMENT STATUS DISTRIBUTION
# ==========================================================

STATUS_DISTRIBUTION = {
    "MANIFEST CREATED": 0.10,
    "IN TRANSIT": 0.40,
    "DELIVERED": 0.50
}


# ==========================================================
# HELPERS
# ==========================================================

def weighted_choice(options: dict):
    """
    Select value based on weighted probability.
    """

    return random.choices(
        population=list(options.keys()),
        weights=list(options.values()),
        k=1
    )[0]


def generate_tracking_id():
    """
    Generate unique carrier tracking ID.
    """

    return (
        f"TRK-"
        f"{uuid.uuid4().hex[:10].upper()}"
    )


# ==========================================================
# SHIPPING GENERATOR
# ==========================================================

def generate_shipping_record(order):
    """
    Generate shipping payload from
    a PostgreSQL order record.
    """

    order_timestamp = datetime.fromisoformat(
        order["created_at"].replace(
            "Z",
            "+00:00"
        )
    )

    # ==========================================
    # SHIPPING TIMELINE
    # ==========================================

    processing_delay_hours = (
        random.randint(2, 6)
    )

    status_update_time = (
        order_timestamp
        + timedelta(
            hours=processing_delay_hours
        )
    )

    # ==========================================
    # CARRIER INFORMATION
    # ==========================================

    carrier_name = weighted_choice(
        CARRIER_DISTRIBUTION
    )

    service_type = weighted_choice(
        SERVICE_TYPE_DISTRIBUTION
    )

    # ==========================================
    # DELIVERY ESTIMATION
    # ==========================================

    if service_type == (
        "Express Delivery"
    ):

        estimated_delivery = (
            status_update_time
            + timedelta(days=2)
        )

    else:

        estimated_delivery = (
            status_update_time
            + timedelta(days=5)
        )

    # ==========================================
    # STATUS
    # ==========================================

    current_status = weighted_choice(
        STATUS_DISTRIBUTION
    )

    # ==========================================
    # FINAL PAYLOAD
    # ==========================================

    return {

        "tracking_id":
            generate_tracking_id(),

        "order_id":
            order["order_id"],

        "carrier_details": {

            "carrier_name":
                carrier_name,

            "service_type":
                service_type
        },

        "fulfillment": {

            "current_status":
                current_status,

            "status_update_time":
                status_update_time.strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),

            "estimated_delivery":
                estimated_delivery.strftime(
                    "%Y-%m-%d"
                )
        }
    }
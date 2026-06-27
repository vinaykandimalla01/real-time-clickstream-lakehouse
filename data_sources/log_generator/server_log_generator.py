import random
from datetime import datetime, timezone


# ==========================================================
# CLIENT IP POOL
# ==========================================================

IP_POOL = [

    "172.56.21.89",
    "198.45.12.34",
    "34.201.45.11",
    "103.45.201.12",
    "192.168.1.15",

    "54.201.32.88",
    "44.192.14.22",
    "13.48.190.110",

    "203.91.112.18",
    "117.214.85.200"
]


# ==========================================================
# CLICKSTREAM → BACKEND API MAPPING
# ==========================================================

EVENT_ENDPOINT_MAPPING = {

    "page_view": (
        "GET",
        "/"
    ),

    "product_view": (
        "GET",
        "/api/v1/products"
    ),

    "add_to_cart": (
        "POST",
        "/api/v1/cart"
    ),

    "purchase_click": (
        "POST",
        "/api/v1/checkout"
    )
}


# ==========================================================
# TIMESTAMP
# ==========================================================

def generate_timestamp():

    return (
        datetime.now(timezone.utc)
        .isoformat(timespec="seconds")
        .replace("+00:00", "Z")
    )


# ==========================================================
# LATENCY SIMULATION
# ==========================================================

def generate_latency(event_type):

    if event_type == "page_view":

        return random.randint(
            15,
            60
        )

    elif event_type == "product_view":

        return random.randint(
            25,
            100
        )

    elif event_type == "add_to_cart":

        return random.randint(
            50,
            150
        )

    elif event_type == "purchase_click":

        return random.randint(
            100,
            300
        )

    return random.randint(
        20,
        100
    )


# ==========================================================
# MAIN GENERATOR
# ==========================================================

def generate_server_log(
    clickstream_event,
    force_failure=False
):
    """
    Generate backend log line.

    force_failure=True is used later
    to inject reconciliation anomalies.
    """

    event_type = (
        clickstream_event[
            "event_type"
        ]
    )

    method, endpoint = (
        EVENT_ENDPOINT_MAPPING[
            event_type
        ]
    )

    timestamp = generate_timestamp()

    ip_address = random.choice(
        IP_POOL
    )

    status_code = 200

    latency = generate_latency(
        event_type
    )

    # =====================================
    # PURCHASE FAILURE INJECTION
    # =====================================

    if (
        event_type == "purchase_click"
        and force_failure
    ):

        status_code = 500

        latency = random.randint(
            1500,
            2500
        )

    session_id = (
        clickstream_event[
            "session_id"
        ]
    )

    return (
        f'{timestamp} '
        f'{ip_address} '
        f'"{method} {endpoint}" '
        f'{status_code} '
        f'{latency}ms '
        f'{session_id}'
    )
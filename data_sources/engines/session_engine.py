import random
import uuid
from datetime import datetime, timezone

from data_sources.postgres_setup.loaders.user_loader import load_users



# ==========================================================
# TENANT CONFIGURATION
# ==========================================================

TENANT_ID = "tenant_nike_global"


# ==========================================================
# DEVICE DISTRIBUTIONS
# ==========================================================

OS_DISTRIBUTION = {
    "Android": 0.45,
    "iOS": 0.30,
    "Windows": 0.15,
    "MacOS": 0.10
}

BROWSER_DISTRIBUTION = {
    "Chrome": 0.60,
    "Safari": 0.25,
    "Edge": 0.10,
    "Firefox": 0.05
}

NETWORK_DISTRIBUTION = {
    "WiFi": 0.55,
    "5G": 0.25,
    "4G": 0.20
}


# ==========================================================
# EXPERIMENTATION
# ==========================================================

AB_TEST_DISTRIBUTION = {
    "control": 0.50,
    "variant_a": 0.25,
    "variant_b": 0.25
}


# ==========================================================
# GEOGRAPHIC DISTRIBUTION
# ==========================================================

COUNTRY_DISTRIBUTION = {
    "India": 0.40,
    "United States": 0.25,
    "United Kingdom": 0.10,
    "Germany": 0.08,
    "Canada": 0.07,
    "Australia": 0.05,
    "Singapore": 0.05
}


# ==========================================================
# TRAFFIC ACQUISITION CHANNELS
# ==========================================================

TRAFFIC_SOURCE_DISTRIBUTION = {
    "organic_search": 0.40,
    "direct": 0.20,
    "social_media": 0.15,
    "paid_ads": 0.15,
    "email_campaign": 0.10
}


# ==========================================================
# CUSTOMER SEGMENTS
# ==========================================================

USER_SEGMENT_DISTRIBUTION = {
    "new_customer": 0.35,
    "returning_customer": 0.45,
    "vip_customer": 0.20
}


# ==========================================================
# COUNTRY → CITY MAPPING
# ==========================================================

COUNTRY_CITY_MAPPING = {

    "India": [
        "Hyderabad",
        "Bangalore",
        "Mumbai",
        "Delhi",
        "Chennai"
    ],

    "United States": [
        "New York",
        "Dallas",
        "Chicago",
        "San Francisco",
        "Seattle"
    ],

    "United Kingdom": [
        "London",
        "Manchester",
        "Birmingham"
    ],

    "Germany": [
        "Berlin",
        "Munich",
        "Hamburg"
    ],

    "Canada": [
        "Toronto",
        "Vancouver",
        "Montreal"
    ],

    "Australia": [
        "Sydney",
        "Melbourne",
        "Brisbane"
    ],

    "Singapore": [
        "Singapore"
    ]
}


# ==========================================================
# USER MASTER DATASET
# ==========================================================

USER_POOL = load_users()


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


def generate_timestamp():
    """
    ISO-8601 UTC timestamp.
    """

    return (
        datetime.now(timezone.utc)
        .isoformat(timespec="milliseconds")
        .replace("+00:00", "Z")
    )


# ==========================================================
# MAIN SESSION GENERATOR
# ==========================================================

def generate_session():
    """
    Generates a realistic e-commerce user session.
    """

    country = weighted_choice(
        COUNTRY_DISTRIBUTION
    )

    city = random.choice(
        COUNTRY_CITY_MAPPING[country]
    )

    selected_user = random.choice(
        USER_POOL
    )

    return {

        # =====================================
        # GLOBAL IDENTIFIERS
        # =====================================

        "tenant_id": TENANT_ID,

        "session_id":
            f"sess_{uuid.uuid4().hex}",

        "user_id":
            selected_user["user_id"],

        "session_start_time":
            generate_timestamp(),

        # =====================================
        # CUSTOMER CONTEXT
        # =====================================

        "user_segment":
            weighted_choice(
                USER_SEGMENT_DISTRIBUTION
            ),

        "traffic_source":
            weighted_choice(
                TRAFFIC_SOURCE_DISTRIBUTION
            ),

        # =====================================
        # GEO CONTEXT
        # =====================================

        "geo_info": {

            "country": country,

            "city": city
        },

        # =====================================
        # DEVICE CONTEXT
        # =====================================

        "device_info": {

            "os":
                weighted_choice(
                    OS_DISTRIBUTION
                ),

            "browser":
                weighted_choice(
                    BROWSER_DISTRIBUTION
                ),

            "network_type":
                weighted_choice(
                    NETWORK_DISTRIBUTION
                )
        },

        # =====================================
        # EXPERIMENTATION
        # =====================================

        "ab_test_group":
            weighted_choice(
                AB_TEST_DISTRIBUTION
            )
    }
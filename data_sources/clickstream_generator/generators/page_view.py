import random
import uuid
from datetime import datetime, timezone


# ============================================================
# PAGE TYPE DISTRIBUTION
# ============================================================

PAGE_TYPE_WEIGHTS = {

    "home": 30,

    "browse_category": 25,

    "search": 20,

    "brand_page": 5,

    "promotion_page": 5,

    "wishlist": 3,

    "cart": 4,

    "checkout": 2,

    "customer_account": 3,

    "order_history": 1,

    "help_center": 1,

    "store_locator": 1
}


# ============================================================
# TRAFFIC SOURCE → REFERRER MAPPING
# ============================================================

TRAFFIC_SOURCE_REFERRERS = {

    "organic_search": [
        "google.com",
        "bing.com",
        "duckduckgo.com"
    ],

    "social_media": [
        "instagram.com",
        "facebook.com",
        "tiktok.com",
        "youtube.com",
        "reddit.com",
        "linkedin.com",
        "twitter.com",
        "pinterest.com"
    ],

    "email_campaign": [
        "gmail.com",
        "outlook.com"
    ],

    "paid_ads": [
        "google_ads",
        "facebook_ads",
        "instagram_ads"
    ],

    "direct": [
        "direct"
    ]
}


# ============================================================
# TRAFFIC SOURCE → CAMPAIGN MAPPING
# ============================================================

TRAFFIC_SOURCE_CAMPAIGNS = {

    "organic_search": [
        None
    ],

    "direct": [
        None
    ],

    "social_media": [
        "influencer_campaign",
        "summer_sale_2026",
        "new_arrivals",
        "air_max_launch"
    ],

    "email_campaign": [
        "email_campaign_june",
        "flash_sale",
        "weekend_offer"
    ],

    "paid_ads": [
        "black_friday_2026",
        "cyber_monday_2026",
        "running_collection",
        "free_shipping_campaign"
    ]
}


# ============================================================
# SEARCH TERMS
# ============================================================

SEARCH_QUERIES = [

    # Footwear

    "running shoes",
    "basketball shoes",
    "walking shoes",
    "trail running shoes",
    "air max",
    "air force 1",
    "jordan shoes",
    "football boots",

    # Apparel

    "hoodie",
    "jacket",
    "t shirt",
    "tracksuit",
    "gym wear",
    "shorts",
    "socks",

    # Accessories

    "backpack",
    "sports watch",
    "water bottle",
    "cap",

    # Electronics

    "iphone",
    "laptop",
    "gaming laptop",
    "wireless headphones",
    "smart watch",
    "bluetooth speaker",

    # Sports

    "cricket bat",
    "football",
    "basketball",
    "yoga mat",

    # Generic

    "new arrivals",
    "best sellers",
    "discounted products",
    "sale items",
    "top rated products"
]


# ============================================================
# HELPERS
# ============================================================

def weighted_choice(weight_dict):

    return random.choices(
        population=list(weight_dict.keys()),
        weights=list(weight_dict.values()),
        k=1
    )[0]


def generate_timestamp():

    return (
        datetime.now(timezone.utc)
        .isoformat(timespec="milliseconds")
        .replace("+00:00", "Z")
    )


def generate_referrer(session):

    return random.choice(
        TRAFFIC_SOURCE_REFERRERS[
            session["traffic_source"]
        ]
    )


def generate_campaign(session):

    return random.choice(
        TRAFFIC_SOURCE_CAMPAIGNS[
            session["traffic_source"]
        ]
    )


def generate_dwell_time(page_type):

    dwell_ranges = {

        "home": (3000, 60000),

        "browse_category": (5000, 120000),

        "search": (4000, 90000),

        "brand_page": (5000, 60000),

        "promotion_page": (3000, 45000),

        "wishlist": (5000, 30000),

        "cart": (3000, 15000),

        "checkout": (5000, 25000),

        "customer_account": (5000, 30000),

        "order_history": (5000, 20000),

        "help_center": (10000, 180000),

        "store_locator": (5000, 60000)
    }

    low, high = dwell_ranges[page_type]

    return random.randint(
        low,
        high
    )


# ============================================================
# MAIN GENERATOR
# ============================================================

def generate_page_view(session):
    """
    Generates a realistic page_view event.
    """

    page_type = weighted_choice(
        PAGE_TYPE_WEIGHTS
    )

    search_query = None

    if page_type == "search":

        search_query = random.choice(
            SEARCH_QUERIES
        )

    return {

        # ====================================================
        # GLOBAL ENVELOPE
        # ====================================================

        "tenant_id":
            session["tenant_id"],

        "event_id":
            str(uuid.uuid4()),

        "session_id":
            session["session_id"],

        "user_id":
            session["user_id"],

        "event_type":
            "page_view",

        # ====================================================
        # PAGE CONTEXT
        # ====================================================

        "page_type":
            page_type,

        "product_id":
            None,

        "event_timestamp":
            generate_timestamp(),

        # ====================================================
        # SESSION CONTEXT
        # ====================================================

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

        # ====================================================
        # PAGE METRICS
        # ====================================================

        "dwell_time_ms":
            generate_dwell_time(
                page_type
            ),

        # ====================================================
        # EVENT PAYLOAD
        # ====================================================

        "payload": {

            "referrer":
                generate_referrer(
                    session
                ),

            "campaign":
                generate_campaign(
                    session
                ),

            "search_query":
                search_query
        }
    }
import random

from data_sources.engines.session_engine import (
    generate_session
)

from data_sources.clickstream_generator.generators.page_view import (
    generate_page_view
)

from data_sources.clickstream_generator.generators.product_view import (
    generate_product_view
)

from data_sources.clickstream_generator.generators.add_to_cart import (
    generate_add_to_cart
)

from data_sources.clickstream_generator.generators.purchase_click import (
    generate_purchase_click
)


# ==========================================================
# FUNNEL PROBABILITIES
# ==========================================================

PRODUCT_VIEW_PROBABILITY = 0.20
ADD_TO_CART_PROBABILITY = 0.20
PURCHASE_PROBABILITY = 0.30


# ==========================================================
# PRODUCT DISCOVERY PAGES
# ==========================================================

PRODUCT_DISCOVERY_PAGES = {

    "home",

    "browse_category",

    "search",

    "brand_page",

    "promotion_page"
}


# ==========================================================
# JOURNEY ORCHESTRATOR
# ==========================================================

def generate_clickstream_journey():
    """
    Generates a realistic customer journey.

    Session
        ↓
    Page View
        ↓
    Product View
        ↓
    Add To Cart
        ↓
    Purchase Click
    """

    events = []

    # ==========================================
    # SESSION
    # ==========================================

    session = generate_session()

    # ==========================================
    # PAGE VIEW
    # ==========================================

    page_view_event = generate_page_view(
        session
    )

    events.append(
        page_view_event
    )

    # ==========================================
    # PRODUCT DISCOVERY CHECK
    # ==========================================

    if (
        page_view_event["page_type"]
        not in PRODUCT_DISCOVERY_PAGES
    ):

        return events

    # ==========================================
    # PRODUCT VIEW
    # ==========================================

    if (
        random.random()
        < PRODUCT_VIEW_PROBABILITY
    ):

        product_view_event = (
            generate_product_view(
                session
            )
        )

        events.append(
            product_view_event
        )

        # ======================================
        # ADD TO CART
        # ======================================

        if (
            random.random()
            < ADD_TO_CART_PROBABILITY
        ):

            add_to_cart_event = (
                generate_add_to_cart(
                    product_view_event
                )
            )

            events.append(
                add_to_cart_event
            )

            # ==================================
            # PURCHASE CLICK
            # ==================================

            if (
                random.random()
                < PURCHASE_PROBABILITY
            ):

                purchase_click_event = (
                    generate_purchase_click(
                        add_to_cart_event
                    )
                )

                events.append(
                    purchase_click_event
                )

    return events
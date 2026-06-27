import logging

from data_sources.logistics_simulator.loaders.orders_loader import (
    load_orders
)

from data_sources.logistics_simulator.generators.shipping_generator import (
    generate_shipping_record
)

from data_sources.logistics_simulator.writers.shipping_writer import (
    write_shipping_records
)


# ==========================================================
# LOGGING
# ==========================================================

logging.basicConfig(
    level=logging.INFO,
    format=(
        "%(asctime)s - "
        "%(levelname)s - "
        "%(message)s"
    )
)

logger = logging.getLogger(__name__)


# ==========================================================
# SHIPPING RUNNER
# ==========================================================

def main():
    """
    Generate shipping records
    from PostgreSQL orders.
    """

    try:

        logger.info(
            "Loading orders dataset..."
        )

        orders = load_orders()

        logger.info(

            f"Loaded "
            f"{len(orders)} "
            f"orders"
        )

        shipping_records = []

        for order in orders:

            shipping_record = (
                generate_shipping_record(
                    order
                )
            )

            shipping_records.append(
                shipping_record
            )

        logger.info(

            f"Generated "
            f"{len(shipping_records)} "
            f"shipping records"
        )

        write_shipping_records(
            shipping_records
        )

        logger.info(
            "Shipping data generation completed successfully"
        )

    except Exception as e:

        logger.exception(
            f"Shipping runner failed: {e}"
        )

        raise


# ==========================================================
# ENTRY POINT
# ==========================================================

if __name__ == "__main__":

    main()
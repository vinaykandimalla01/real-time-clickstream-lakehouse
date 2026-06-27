import csv
import logging

from configs.settings import POSTGRES_DATASET_DIR

logger = logging.getLogger(__name__)


# ==========================================================
# DATASET PATH
# ==========================================================

ORDERS_FILE = (
    POSTGRES_DATASET_DIR / "orders.csv"
)


# ==========================================================
# SCHEMA
# ==========================================================

ORDER_COLUMNS = [
    "order_id",
    "user_id",
    "product_id",
    "order_amount",
    "payment_status",
    "created_at"
]


# ==========================================================
# SINGLE ORDER
# ==========================================================

def write_order(order):

    file_exists = ORDERS_FILE.exists()

    with open(
        ORDERS_FILE,
        mode="a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=ORDER_COLUMNS
        )

        if (
            not file_exists
            or file.tell() == 0
        ):
            writer.writeheader()

        writer.writerow(order)


# ==========================================================
# MULTIPLE ORDERS
# ==========================================================

def write_orders(orders):

    with open(
        ORDERS_FILE,
        mode="w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=ORDER_COLUMNS
        )

        writer.writeheader()

        writer.writerows(orders)

    logger.info(
        f"Wrote {len(orders)} orders"
    )

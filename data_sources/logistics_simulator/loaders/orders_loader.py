import pandas as pd

from configs.settings import POSTGRES_DATASET_DIR


# ==========================================================
# FILE LOCATION
# ==========================================================

ORDERS_FILE_PATH = (
    POSTGRES_DATASET_DIR / "orders.csv"
)


# ==========================================================
# LOAD ORDERS
# ==========================================================

def load_orders():
    """
    Load PostgreSQL orders dataset.

    Returns:
        List[dict]
    """

    if not ORDERS_FILE_PATH.exists():

        raise FileNotFoundError(

            f"Orders file not found: "
            f"{ORDERS_FILE_PATH}"
        )

    orders_df = pd.read_csv(
        ORDERS_FILE_PATH
    )

    return orders_df.to_dict(
        orient="records"
    )

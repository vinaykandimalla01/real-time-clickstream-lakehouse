import pandas as pd

from configs.settings import POSTGRES_DATASET_DIR
from data_sources.clickstream_generator.loaders.product_loader import (
    load_products
)


# ==========================================================
# OUTPUT PATH
# ==========================================================

POSTGRES_PRODUCTS_PATH = (
    POSTGRES_DATASET_DIR / "products.csv"
)


# ==========================================================
# STATUS CONVERSION
# ==========================================================

STATUS_MAPPING = {

    "ACTIVE": True,

    "INACTIVE": False
}


# ==========================================================
# MAIN GENERATOR
# ==========================================================

def generate_products_dataset():
    """
    Transform clickstream product catalog
    into PostgreSQL products dataset.
    """

    products = load_products()

    postgres_products = []

    for product in products:

        postgres_products.append({

            "product_id":
                product["product_id"],

            "product_name":
                product["product_name"],

            "base_price":
                product["price"],

            "stock_count":
                product["inventory_quantity"],

            "is_active":
                STATUS_MAPPING.get(
                    product["product_status"],
                    False
                )
        })

    postgres_products_df = pd.DataFrame(
        postgres_products
    )

    postgres_products_df.to_csv(
        POSTGRES_PRODUCTS_PATH,
        index=False
    )

    print(
        f"Generated "
        f"{len(postgres_products_df)} "
        f"products"
    )

    print(
        f"Saved to "
        f"{POSTGRES_PRODUCTS_PATH}"
    )


# ==========================================================
# LOCAL TEST
# ==========================================================

if __name__ == "__main__":

    generate_products_dataset()

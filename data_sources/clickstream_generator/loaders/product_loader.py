import pandas as pd

from configs.settings import CLICKSTREAM_DATASET_DIR

PRODUCT_CATALOG_PATH = (
    CLICKSTREAM_DATASET_DIR / "products.csv"
)

def load_products():

    products_df = pd.read_csv(
        PRODUCT_CATALOG_PATH
    )

    return products_df.to_dict(
        orient="records"
    )

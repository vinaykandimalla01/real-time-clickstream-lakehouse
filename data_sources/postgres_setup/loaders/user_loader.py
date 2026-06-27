import pandas as pd

from configs.settings import POSTGRES_DATASET_DIR


# ==========================================================
# DATASET PATH
# ==========================================================

USER_DATASET_PATH = (
    POSTGRES_DATASET_DIR / "users.csv"
)


# ==========================================================
# LOAD USERS
# ==========================================================

def load_users():
    """
    Load user master dataset.
    """

    users_df = pd.read_csv(
        USER_DATASET_PATH
    )

    return users_df.to_dict(
        orient="records"
    )

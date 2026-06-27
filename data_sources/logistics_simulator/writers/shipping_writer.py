import json
import logging

from configs.settings import LOGISTICS_DATASET_DIR


logger = logging.getLogger(__name__)


DATASET_DIR = (
    LOGISTICS_DATASET_DIR
)

OUTPUT_FILE = (
    DATASET_DIR / "shipping_data.json"
)


def write_shipping_records(
    shipping_records
):

    DATASET_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    

    with open(
        OUTPUT_FILE,
        mode="w",
        encoding="utf-8"
    ) as file:

        json.dump(
            shipping_records,
            file,
            indent=4,
            ensure_ascii=False
        )

        file.flush()

   

    logger.info(

        f"Successfully wrote "
        f"{len(shipping_records)} "
        f"shipping records to "
        f"{OUTPUT_FILE}"
    )

import logging

from configs.settings import CLICKSTREAM_TOPIC
from data_sources.clickstream_generator.orchestrators.clickstream_orchestrator import (
    generate_clickstream_journey
)

from data_sources.producer.kafka_producer import (
    send_clickstream_event,
    close_producers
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


# ==========================================================
# CONFIG
# ==========================================================

TOPIC_NAME = CLICKSTREAM_TOPIC

TOTAL_SESSIONS = 100


# ==========================================================
# RUNNER
# ==========================================================

def main():

    total_events_sent = 0

    try:

        logging.info(
            "Clickstream Runner Started"
        )

        for session_number in range(
            TOTAL_SESSIONS
        ):

            journey = (
                generate_clickstream_journey()
            )

            for event in journey:

                send_clickstream_event(
                    TOPIC_NAME,
                    event
                )

                total_events_sent += 1

            logging.info(

                f"Completed Session "
                f"{session_number + 1} | "
                f"Journey Events="
                f"{len(journey)}"
            )

        logging.info(

            f"Runner Finished | "
            f"Total Events Sent="
            f"{total_events_sent}"
        )

    except Exception as e:

        logging.error(
            f"Runner Failed: {e}"
        )

        raise

    finally:

        close_producers()


# ==========================================================
# ENTRY POINT
# ==========================================================

if __name__ == "__main__":

    main()

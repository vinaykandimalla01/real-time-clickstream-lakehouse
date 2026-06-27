import logging

from configs.settings import SERVER_LOG_TOPIC
from data_sources.clickstream_generator.orchestrators.clickstream_orchestrator import (
    generate_clickstream_journey
)

from data_sources.log_generator.server_log_generator import (
    generate_server_log
)

from data_sources.producer.kafka_producer import (
    send_log_event,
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
# KAFKA CONFIG
# ==========================================================

TOPIC_NAME = SERVER_LOG_TOPIC


# ==========================================================
# TEST VOLUME
# ==========================================================

TOTAL_SESSIONS = 100


# ==========================================================
# RUNNER
# ==========================================================

def main():

    total_logs_sent = 0

    try:

        logging.info(
            "Server Log Runner Started"
        )

        for session_number in range(
            TOTAL_SESSIONS
        ):

            journey = (
                generate_clickstream_journey()
            )

            for event in journey:

                log_line = (
                    generate_server_log(
                        event
                    )
                )

                send_log_event(
                    TOPIC_NAME,
                    log_line
                )

                total_logs_sent += 1

            logging.info(

                f"Completed Session "
                f"{session_number + 1} | "
                f"Logs Generated="
                f"{len(journey)}"
            )

        logging.info(

            f"Runner Finished | "
            f"Total Logs Sent="
            f"{total_logs_sent}"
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

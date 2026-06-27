from kafka import KafkaProducer
import json
import logging

from configs.settings import KAFKA_PRODUCER_BOOTSTRAP_SERVERS


# ==========================================================
# LOGGING CONFIGURATION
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
# CLICKSTREAM PRODUCER
# ==========================================================

clickstream_producer = KafkaProducer(

    bootstrap_servers=KAFKA_PRODUCER_BOOTSTRAP_SERVERS,

    value_serializer=lambda v:
        json.dumps(v).encode("utf-8"),

    acks="all",

    retries=5
)


# ==========================================================
# LOG PRODUCER
# ==========================================================

log_producer = KafkaProducer(

    bootstrap_servers=KAFKA_PRODUCER_BOOTSTRAP_SERVERS,

    value_serializer=lambda v:
        v.encode("utf-8"),

    acks="all",

    retries=5
)


# ==========================================================
# SEND CLICKSTREAM EVENT
# ==========================================================

def send_clickstream_event(
    topic,
    event
):
    """
    Sends a clickstream event to Kafka.
    """

    try:

        future = (
            clickstream_producer.send(
                topic,
                value=event
            )
        )

        metadata = future.get(
            timeout=10
        )

        logging.info(

            f"Clickstream Event Sent | "

            f"Topic={metadata.topic} | "

            f"Partition={metadata.partition} | "

            f"Offset={metadata.offset}"
        )

        return metadata

    except Exception as e:

        logging.error(

            f"Failed To Send "
            f"Clickstream Event: {e}"
        )

        raise


# ==========================================================
# SEND LOG EVENT
# ==========================================================

def send_log_event(
    topic,
    log_message
):
    """
    Sends a log message to Kafka.
    """

    try:

        future = (
            log_producer.send(
                topic,
                value=log_message
            )
        )

        metadata = future.get(
            timeout=10
        )

        logging.info(

            f"Log Event Sent | "

            f"Topic={metadata.topic} | "

            f"Partition={metadata.partition} | "

            f"Offset={metadata.offset}"
        )

        return metadata

    except Exception as e:

        logging.error(

            f"Failed To Send "
            f"Log Event: {e}"
        )

        raise


# ==========================================================
# CLOSE PRODUCERS
# ==========================================================

def close_producers():
    """
    Gracefully closes Kafka producers.
    """

    try:

        clickstream_producer.flush()

        log_producer.flush()

        clickstream_producer.close()

        log_producer.close()

        logging.info(
            "Kafka Producers Closed Successfully"
        )

    except Exception as e:

        logging.error(
            f"Error Closing Producers: {e}"
        )

        raise

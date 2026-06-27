import logging

from configs.settings import (
    CLICKSTREAM_TOPIC,
    SERVER_LOG_TOPIC
)

from data_sources.clickstream_generator.orchestrators.clickstream_orchestrator import (
    generate_clickstream_journey
)

from data_sources.log_generator.server_log_generator import (
    generate_server_log
)

from data_sources.producer.kafka_producer import (
    send_clickstream_event,
    send_log_event,
    close_producers
)

from data_sources.postgres_setup.generators.orders_generator import (
    generate_order_from_purchase
)

from data_sources.postgres_setup.writers.orders_writer import (
    write_orders
)

from data_sources.logistics_simulator.runners.shipping_runner import (
    main as generate_shipping_data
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
# TEST VOLUME
# ==========================================================

TOTAL_SESSIONS = 1000


# ==========================================================
# MASTER RUNNER
# ==========================================================

def main():

    total_clickstream_events = 0
    total_server_logs = 0
    total_orders = 0

    generated_orders = []

    try:

        logging.info(
            "Master Event Runner Started"
        )

        for session_number in range(
            TOTAL_SESSIONS
        ):

            journey = (
                generate_clickstream_journey()
            )

            for event in journey:

                # =================================
                # CLICKSTREAM EVENT
                # =================================

                send_clickstream_event(
                    CLICKSTREAM_TOPIC,
                    event
                )

                total_clickstream_events += 1

                # =================================
                # MATCHING SERVER LOG
                # =================================

                server_log = (
                    generate_server_log(
                        event
                    )
                )

                send_log_event(
                    SERVER_LOG_TOPIC,
                    server_log
                )

                total_server_logs += 1

                # =================================
                # PURCHASE → ORDER
                # =================================

                if (
                    event["event_type"]
                    == "purchase_click"
                ):

                    order = (
                        generate_order_from_purchase(
                            event
                        )
                    )

                    generated_orders.append(
                        order
                    )

                    total_orders += 1

            logging.info(

                f"Completed Session "
                f"{session_number + 1} | "
                f"Journey Events="
                f"{len(journey)}"
            )

        # =====================================
        # SAVE ORDERS
        # =====================================

        if generated_orders:

            logging.info(
                "Writing generated orders..."
            )

            write_orders(
                generated_orders
            )

            logging.info(
                "Orders written successfully."
            )

            # =====================================
            # GENERATE SHIPPING DATA
            # =====================================

            logging.info(
                "Generating shipping data..."
            )

            generate_shipping_data()

            logging.info(
                "Shipping data generated successfully."
            )

        logging.info(

            f"Runner Finished | "
            f"Clickstream Events="
            f"{total_clickstream_events} | "
            f"Server Logs="
            f"{total_server_logs} | "
            f"Orders="
            f"{total_orders}"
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
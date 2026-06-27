from clickstream_generator.orchestrators.clickstream_orchestrator import (
    generate_clickstream_journey
)

from log_generator.server_log_generator import (
    generate_server_log
)


def test_master_runner():

    TOTAL_JOURNEYS = 20

    for journey_number in range(
        TOTAL_JOURNEYS
    ):

        journey = (
            generate_clickstream_journey()
        )

        print("\n")
        print("=" * 100)

        print(
            f"JOURNEY {journey_number + 1}"
        )

        print("=" * 100)

        for event in journey:

            print("\nCLICKSTREAM EVENT")
            print("-" * 50)

            print(event)

            print("\nMATCHING SERVER LOG")
            print("-" * 50)

            server_log = (
                generate_server_log(
                    event
                )
            )

            print(server_log)

        print("\n")
        print(
            f"Journey contains "
            f"{len(journey)} events"
        )

        print("=" * 100)


if __name__ == "__main__":

    test_master_runner()
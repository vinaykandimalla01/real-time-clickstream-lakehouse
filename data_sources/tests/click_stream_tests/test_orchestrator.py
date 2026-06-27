from clickstream_generator.orchestrators.clickstream_orchestrator import (
    generate_clickstream_journey
)

for _ in range(50):

    events = generate_clickstream_journey()

    print(
        f"Journey contains {len(events)} events"
    )
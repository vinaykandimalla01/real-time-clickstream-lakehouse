from configs.settings import CLICKSTREAM_TOPIC
from producer.kafka_producer import clickstream_producer

event = {
    "tenant_id": "tenant_nike_global",
    "event_id": "evt_001",
    "session_id": "sess_001",
    "user_id": "usr_001",
    "event_type": "page_view",
    "page_type": "home"
}

future = clickstream_producer.send(
    CLICKSTREAM_TOPIC,
    value=event
)

future.get(timeout=10)

clickstream_producer.flush()

print("Clickstream event sent successfully")

from configs.settings import SERVER_LOG_TOPIC
from producer.kafka_producer import log_producer

log_line = (
    '2026-06-03T21:05:32Z '
    '172.56.21.89 '
    '"GET /api/v1/products" '
    '200 '
    '45ms '
    'sess_123'
)

future = log_producer.send(
    SERVER_LOG_TOPIC,
    value=log_line
)

future.get(timeout=10)

log_producer.flush()

print("Server log sent successfully")

from postgres_setup.writers.orders_writer import (
    write_orders
)


sample_orders = [

    {
        "order_id": "ORD-001",
        "user_id": "usr_000001",
        "product_id": "P000001",
        "order_amount": 99.99,
        "payment_status": "SUCCESS",
        "created_at": "2026-06-24T10:00:00Z"
    },

    {
        "order_id": "ORD-002",
        "user_id": "usr_000002",
        "product_id": "P000002",
        "order_amount": 149.99,
        "payment_status": "SUCCESS",
        "created_at": "2026-06-24T10:05:00Z"
    }

]

write_orders(
    sample_orders
)

print(
    "Orders written successfully."
)
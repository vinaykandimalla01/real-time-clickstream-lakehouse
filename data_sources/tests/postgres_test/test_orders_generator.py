from postgres_setup.generators.orders_generator import (
    generate_order_from_purchase
)

sample_purchase_click = {

    "user_id": "usr_000001",

    "product_id": "P000001",

    "event_timestamp": "2026-06-24T10:00:00Z",

    "payload": {

        "order_id": "ORD-20260624-ABC12345",

        "transaction_amount": 199.99
    }
}

order = generate_order_from_purchase(
    sample_purchase_click
)

print("\nGenerated Order:\n")

for key, value in order.items():

    print(
        f"{key}: {value}"
    )
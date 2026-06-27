from logistics_simulator.loaders.orders_loader import (
    load_orders
)

from logistics_simulator.generators.shipping_generator import (
    generate_shipping_record
)


orders = load_orders()

shipping_record = (
    generate_shipping_record(
        orders[0]
    )
)

print("\nGenerated Shipping Record\n")

print(shipping_record)
from logistics_simulator.loaders.orders_loader import (
    load_orders
)


orders = load_orders()

print(
    f"\nLoaded {len(orders)} orders\n"
)

for order in orders[:5]:

    print(order)

    print(
        "-" * 100
    )
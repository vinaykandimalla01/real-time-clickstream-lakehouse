from logistics_simulator.loaders.orders_loader import (
    load_orders
)

from logistics_simulator.generators.shipping_generator import (
    generate_shipping_record
)

from logistics_simulator.writers.shipping_writer import (
    write_shipping_records
)


orders = load_orders()

shipping_records = []

for order in orders:

    shipping_records.append(

        generate_shipping_record(
            order
        )
    )

write_shipping_records(
    shipping_records
)

print(

    f"\nGenerated "
    f"{len(shipping_records)} "
    f"shipping records\n"
)
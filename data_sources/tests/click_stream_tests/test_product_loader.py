from clickstream_generator.loaders.product_loader import (
    load_products
)

products = load_products()

print(f"Total Products: {len(products)}")

print(products[0])
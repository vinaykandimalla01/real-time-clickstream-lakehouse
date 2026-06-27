from engines.session_engine import (
    generate_session
)

from clickstream_generator.generators.product_view import (
    generate_product_view
)

from clickstream_generator.generators.add_to_cart import (
    generate_add_to_cart
)


session = generate_session()

product_view_event = generate_product_view(
    session
)

add_to_cart_event = generate_add_to_cart(
    product_view_event
)

print("PRODUCT VIEW")
print(product_view_event)

print()

print("ADD TO CART")
print(add_to_cart_event)
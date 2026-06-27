from engines.session_engine import (
    generate_session
)

from clickstream_generator.generators.product_view import (
    generate_product_view
)

session = generate_session()

for _ in range(5):

    event = generate_product_view(
        session
    )

    print(event)
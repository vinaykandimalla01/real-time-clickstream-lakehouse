from pprint import pprint

from engines.session_engine import (
    generate_session
)

from clickstream_generator.generators.page_view import (
    generate_page_view
)


for _ in range(10):

    session = generate_session()

    event = generate_page_view(
        session
    )

    pprint(event)

    print("=" * 120)
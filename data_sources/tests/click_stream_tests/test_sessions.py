
from engines.session_engine import (
    generate_session
)

for i in range(5):

    print(
        generate_session()
    )

    print("-" * 100)
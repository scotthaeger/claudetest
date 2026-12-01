from src.core.discount import calculate_discount


def discount_response(price, percentage):
    """Return a consistent API response envelope."""

    # Validate externally supplied values through
    # the domain function before constructing output.
    try:
        discount = calculate_discount(
            price, percentage
        )
    except ValueError as exc:
        return {
            "error": str(exc)
        }

    return {
        "data": {
            "discount": discount
        }
    }

import math
from numbers import Real


def calculate_discount(price, percentage):
    """Calculate a discount with domain validation."""

    if (
        isinstance(price, bool)
        or not isinstance(price, Real)
        or not math.isfinite(price)
    ):
        raise ValueError("price must be a finite number")

    if (
        isinstance(percentage, bool)
        or not isinstance(percentage, Real)
        or not math.isfinite(percentage)
    ):
        raise ValueError(
            "percentage must be a finite number"
        )

    if price < 0:
        raise ValueError(
            "price must be nonnegative"
        )

    if not 0 <= percentage <= 100:
        raise ValueError(
            "percentage must be between 0 and 100"
        )

    return price * (percentage / 100)

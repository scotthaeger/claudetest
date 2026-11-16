from src.core.discount import calculate_discount


def discount_response(price, percentage):
    return {
        "discount": calculate_discount(
            price, percentage
        )
    }

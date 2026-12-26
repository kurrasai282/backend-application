"""Module for calculating selling prices after discounts."""


def calculate_selling_price(price: float, discount_percent: float) -> float:
    """Return the price after applying a discount."""

    if not isinstance(price, (int, float)) or not isinstance(
        discount_percent, (int, float)
    ):
        raise TypeError("Price and discount must be numbers.")

    if price < 0:
        raise ValueError("Price cannot be negative.")

    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Discount must be between 0 and 100.")

    return price * (1 - discount_percent / 100)

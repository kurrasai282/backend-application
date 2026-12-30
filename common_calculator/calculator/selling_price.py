"""Module for calculating selling prices after discounts."""


def calculate_selling_price(price: float, discount_percent: float) -> float:
    """Return the selling price after applying a discount."""

    try:
        if not isinstance(price, (int, float)) or isinstance(price, bool):
            raise TypeError("Price must be a number.")

        if not isinstance(discount_percent, (int, float)) or isinstance(
            discount_percent, bool
        ):
            raise TypeError("Discount must be a number.")

        if price < 0:
            raise ValueError("Price cannot be negative.")

        if discount_percent < 0 or discount_percent > 100:
            raise ValueError("Discount must be between 0 and 100.")

        selling_price = price * (1 - discount_percent / 100)

    except TypeError as exc:
        print("Type Error:", exc)
        raise

    except ValueError as exc:
        print("Value Error:", exc)
        raise

    else:
        print("Selling price calculated successfully.")
        return selling_price

    finally:
        print("Selling price calculation completed.")


# Test cases
try:
    print("Selling Price:", calculate_selling_price(1000, 20))
except (TypeError, ValueError) as exc:
    print("Error:", exc)

try:
    print("Selling Price:", calculate_selling_price(500, 10))
except (TypeError, ValueError) as exc:
    print("Error:", exc)

try:
    print("Selling Price:", calculate_selling_price(100, 20))
except (TypeError, ValueError) as exc:
    print("Error:", exc)

try:
    print("Selling Price:", calculate_selling_price(-100, 20))
except (TypeError, ValueError) as exc:
    print("Error:", exc)

try:
    print("Selling Price:", calculate_selling_price(500, 120))
except (TypeError, ValueError) as exc:
    print("Error:", exc)


"""Module 01: Variables and Data Types.

Reusable implementations demonstrating Python's
fundamental data types and type conversions.
"""


def get_data_type(value):
    """Return the name of the value's data type."""
    return type(value).__name__


def convert_to_integer(value):
    """Convert a compatible value to an integer."""
    return int(value)


def convert_to_float(value):
    """Convert a compatible value to a floating-point number."""
    return float(value)


def convert_to_string(value):
    """Convert a value to a string."""
    return str(value)


def convert_to_boolean(value):
    """Convert a value to its Boolean equivalent."""
    return bool(value)


def create_user_profile(name, age, is_active):
    """Create a dictionary representing a user profile."""
    return {
        "name": str(name),
        "age": int(age),
        "is_active": bool(is_active)
    }


def calculate_total_price(price, quantity):
    """Calculate the total price of a product."""
    return float(price) * int(quantity)


def swap_values(first, second):
    """Return two values in reversed order."""
    return second, first

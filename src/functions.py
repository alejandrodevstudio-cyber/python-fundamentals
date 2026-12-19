"""Module 05: Functions. Educational reusable implementations."""

def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

def rectangle_area(width, height):
    if width < 0 or height < 0:
        raise ValueError("Dimensions cannot be negative")
    return width * height

def average(*values):
    if not values:
        raise ValueError("At least one value is required")
    return sum(values) / len(values)

def build_profile(name, **details):
    return {"name": name, **details}

def apply_operation(value, operation):
    return operation(value)

def make_multiplier(factor):
    def multiply(value):
        return value * factor
    return multiply

def min_max(values):
    items = list(values)
    if not items:
        raise ValueError("At least one value is required")
    return min(items), max(items)

def convert_temperature(celsius):
    return celsius * 9 / 5 + 32

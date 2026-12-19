"""Module 14: Exception Handling. Educational reusable implementations."""

def parse_integer(text, default=None):
    try:
        return int(text)
    except (ValueError, TypeError):
        return default


def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


def require_positive(value):
    if value <= 0:
        raise ValueError("Expected a positive value")
    return value


def lookup(mapping, key, default=None):
    try:
        return mapping[key]
    except KeyError:
        return default


def parse_all(values):
    valid, invalid = [], []
    for value in values:
        try:
            valid.append(int(value))
        except (ValueError, TypeError):
            invalid.append(value)
    return valid, invalid

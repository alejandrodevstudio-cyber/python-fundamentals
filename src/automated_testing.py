"""Small functions for practising test design and boundary cases."""
def clamp(value, lower, upper):
    if lower > upper:
        raise ValueError('Invalid bounds')
    return max(lower, min(value, upper))

def shipping_fee(total):
    if total < 0:
        raise ValueError('Negative total')
    return 0 if total >= 50 else 5

def parse_flag(value):
    value = value.strip().lower()
    if value not in ('true', 'false'):
        raise ValueError('Expected true or false')
    return value == 'true'

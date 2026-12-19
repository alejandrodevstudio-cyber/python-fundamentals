"""Reference assertions; run from the root with python -m solutions.19_automated_testing."""
from src.automated_testing import clamp, shipping_fee, parse_flag
assert clamp(-1, 0, 10) == 0
assert clamp(11, 0, 10) == 10
assert shipping_fee(50) == 0
assert parse_flag('TRUE') is True
try:
    parse_flag('yes')
except ValueError:
    pass
else:
    raise AssertionError('Expected ValueError')

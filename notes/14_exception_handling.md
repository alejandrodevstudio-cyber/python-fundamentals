# Module 14 — Exception Handling

## Concepts

Catch only expected exceptions. Use `raise` for invalid input, `else` for successful execution and `finally` for cleanup. Returning a fallback is appropriate only when the caller can distinguish failure or accepts the fallback. `int()` truncates floating-point values; these examples are conversion helpers, not strict integer validators.

## Implementations

- `parse_integer`
- `safe_divide`
- `require_positive`
- `lookup`
- `parse_all`

## Practice and validation

- 5 practice exercises and AI-assisted reference solutions.
- 15 unit tests. Run `python -m unittest discover -s tests -v`.
- These examples are educational, not production-ready or evidence of independent mastery.

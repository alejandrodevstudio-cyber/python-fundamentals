# Module 11 — Enumerate And Zip

## Concepts

`enumerate()` produces index-value pairs, optionally starting at another integer. `zip()` combines iterables positionally and normally stops at the shortest; `strict=True` raises ValueError when lengths differ (Python 3.10+). Both return lazy iterators. Duplicate keys in a dictionary retain the last value.

## Implementations

- `indexed_items`
- `pair_items`
- `build_mapping`
- `matching_positions`
- `pairwise_totals`

## Practice and validation

- 5 practice exercises and AI-assisted reference solutions.
- 15 unit tests. Run `python -m unittest discover -s tests -v`.
- These examples are educational, not production-ready or evidence of independent mastery.

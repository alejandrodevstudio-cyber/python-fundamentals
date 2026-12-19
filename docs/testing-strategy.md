# Testing strategy

Run `python -m unittest discover -s tests -v` from the root. The verified local suite contains 317 tests. Cases include normal behaviour, boundaries, expected exceptions and temporary-file fixtures. Manual CLI smoke checks cover the five tools. CI is configured for Python 3.11 and 3.12. Passing tests do not establish exhaustive coverage.

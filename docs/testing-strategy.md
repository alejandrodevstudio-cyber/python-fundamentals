# Testing strategy

Run `python -m unittest discover -s tests -v` from the root. The verified local suite contains 334 tests. Cases include normal behaviour, boundaries, expected exceptions and temporary-file fixtures. Five subprocess CLI tests cover all tools; regression tests include invalid inputs and simulated persistence failures. Compile all Python files with `python -m compileall -q src exercises solutions projects tests`. CI is configured for Python 3.11, 3.12 and 3.13. Passing tests do not establish exhaustive coverage.

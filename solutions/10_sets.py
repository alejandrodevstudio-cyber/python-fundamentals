"""Module 10: Sets — Solutions."""


# Exercise 1: Find the union of {1, 2} and {2, 3}.
print({1, 2} | {2, 3})


# Exercise 2: Find the intersection of {1, 2} and {2, 3}.
print({1, 2} & {2, 3})


# Exercise 3: Find required items {1, 2} missing from {2, 3}.
print({1, 2} - {2, 3})


# Exercise 4: Find items appearing in exactly one of two sets.
print({1, 2} ^ {2, 3})


# Exercise 5: Check if {1} is a subset of {1, 2}.
print({1} <= {1, 2})

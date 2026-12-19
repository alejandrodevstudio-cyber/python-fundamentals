"""Module 17: Algorithms — Solutions."""


# Exercise 1: Locate a target with linear search.
print(next((i for i, x in enumerate([3, 1, 2]) if x == 1), -1))


# Exercise 2: Find a target in a sorted list using bisect.
from bisect import bisect_left
items = [1, 3, 5]
i = bisect_left(items, 3)
print(i if i < len(items) and items[i] == 3 else -1)


# Exercise 3: Sort a list without modifying it.
items = [3, 1, 2]
print(sorted(items), items)


# Exercise 4: Find two distinct indices summing to 9.
items = [2, 7, 11]
print(next(((i, j) for i in range(len(items)) for j in range(i+1, len(items)) if items[i]+items[j] == 9), None))


# Exercise 5: Compute the greatest common divisor.
from math import gcd
print(gcd(48, 18))

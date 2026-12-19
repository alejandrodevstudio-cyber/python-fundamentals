"""Module 08: Tuples — Solutions."""


# Exercise 1: Swap the elements of (1, 2).
a, b = (1, 2)
print((b, a))


# Exercise 2: Calculate the distance from (0, 0) to (3, 4).
from math import hypot
print(hypot(3, 4))


# Exercise 3: Unpack a record ("Ada", 30, True) into three variables.
name, age, active = ("Ada", 30, True)
print(name, age, active)


# Exercise 4: Find the minimum and maximum of (5, 1, 9).
values = (5, 1, 9)
print((min(values), max(values)))


# Exercise 5: Concatenate (1,) and (2, 3).
print((1,) + (2, 3))

"""Module 07: Lists — Solutions."""


# Exercise 1: Remove duplicates from [3, 1, 3, 2], preserving order.
print(list(dict.fromkeys([3, 1, 3, 2])))


# Exercise 2: Sort [3, -1, 2] in ascending order.
print(sorted([3, -1, 2]))


# Exercise 3: Keep only positive numbers from [-2, 0, 3].
print([x for x in [-2, 0, 3] if x > 0])


# Exercise 4: Find the first index of 5 in [4, 5, 5].
print([4, 5, 5].index(5))


# Exercise 5: Split [1, 2, 3, 4, 5] into chunks of two.
items = [1, 2, 3, 4, 5]
print([items[i:i+2] for i in range(0, len(items), 2)])

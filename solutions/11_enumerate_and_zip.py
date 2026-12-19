"""Module 11: Enumerate And Zip — Solutions."""


# Exercise 1: Number ["Python", "SQL"] starting at 1.
print(list(enumerate(["Python", "SQL"], start=1)))


# Exercise 2: Pair [1, 2] with ["a", "b"].
print(list(zip([1, 2], ["a", "b"], strict=True)))


# Exercise 3: Create a mapping from ["a", "b"] and [1, 2].
print(dict(zip(["a", "b"], [1, 2], strict=True)))


# Exercise 4: Find every position of "a" in ["a", "b", "a"].
print([i for i, item in enumerate(["a", "b", "a"]) if item == "a"])


# Exercise 5: Add corresponding elements of [1, 2] and [3, 4].
print([a+b for a,b in zip([1,2],[3,4],strict=True)])

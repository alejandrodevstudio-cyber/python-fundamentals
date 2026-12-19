"""Module 12: Lambda Map And Filter — Solutions."""


# Exercise 1: Square each number in [1, 2, 3] with map.
print(list(map(lambda x: x*x, [1,2,3])))


# Exercise 2: Keep even numbers in [1, 2, 3, 4] with filter.
print(list(filter(lambda x: x%2==0, [1,2,3,4])))


# Exercise 3: Sort ["long", "a", "bb"] by length.
print(sorted(["long", "a", "bb"], key=lambda x: len(x)))


# Exercise 4: Convert ["a", "b"] to uppercase with map.
print(list(map(str.upper, ["a", "b"])))


# Exercise 5: Filter falsy values from [0, 1, "", None].
print(list(filter(None, [0, 1, "", None])))

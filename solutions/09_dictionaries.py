"""Module 09: Dictionaries — Solutions."""


# Exercise 1: Count occurrences in ["a", "b", "a"].
counts = {}
for item in ["a", "b", "a"]:
    counts[item] = counts.get(item, 0) + 1
print(counts)


# Exercise 2: Group two products x and y under category A.
groups = {}
for name in ["x", "y"]:
    groups.setdefault("A", []).append(name)
print(groups)


# Exercise 3: Merge {"x": 1} with {"x": 2, "y": 3}.
print({**{"x": 1}, **{"x": 2, "y": 3}})


# Exercise 4: Sum the quantities in {"a": 2, "b": 3}.
print(sum({"a": 2, "b": 3}.values()))


# Exercise 5: Copy {"a": 3} and subtract two from the copy.
stock = {"a": 3}
updated = stock.copy()
updated["a"] -= 2
print(updated, stock)

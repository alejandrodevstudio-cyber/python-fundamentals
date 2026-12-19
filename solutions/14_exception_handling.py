"""Module 14: Exception Handling — Solutions."""


# Exercise 1: Parse an invalid integer using a fallback.
try:
    print(int("x"))
except ValueError:
    print(0)


# Exercise 2: Handle division by zero.
try:
    print(1 / 0)
except ZeroDivisionError:
    print("Undefined")


# Exercise 3: Reject a non-positive value.
def validate(value):
    if value <= 0:
        raise ValueError("Positive required")
    return value
print(validate(5))


# Exercise 4: Read a missing dictionary key safely.
print({}.get("name", "Unknown"))


# Exercise 5: Separate valid and invalid integer strings.
valid, invalid = [], []
for value in ["1", "x", "2"]:
    try:
        valid.append(int(value))
    except ValueError:
        invalid.append(value)
print(valid, invalid)

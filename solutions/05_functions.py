"""Module 05: Functions — Solutions."""


# Exercise 1: Define a greeting function with a default greeting.
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"
print(greet("Alex"))


# Exercise 2: Define a function returning rectangle area.
def area(width, height):
    return width * height
print(area(3, 4))


# Exercise 3: Define a function averaging any positive number of arguments.
def average(*values):
    if not values:
        raise ValueError("At least one value is required")
    return sum(values) / len(values)
print(average(2, 4, 6))


# Exercise 4: Create a profile using keyword arguments.
def profile(name, **details):
    return {"name": name, **details}
print(profile("Alex", age=25))


# Exercise 5: Define a Celsius-to-Fahrenheit conversion.
def convert(celsius):
    return celsius * 9 / 5 + 32
print(convert(25))

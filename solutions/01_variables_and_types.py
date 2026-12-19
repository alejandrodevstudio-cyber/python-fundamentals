
"""Module 01 — Variables and Data Types.

Reviewed solutions to the independent practice exercises.
"""


# Exercise 1 — Variables and type inspection

name = "Alejandro"
age = 25
is_developer = True

print(name, type(name))
print(age, type(age))
print(is_developer, type(is_developer))


# Exercise 2 — Integer conversion

number = "250"
number_int = int(number)

print(number_int)


# Exercise 3 — Float conversion

price = "19.95"

print(float(price))


# Exercise 4 — String conversion

quantity = 150

print(str(quantity))


# Exercise 5 — Boolean conversion

value_1 = 0
value_2 = 25
value_3 = ""
value_4 = "False"
value_5 = None

print(bool(value_1))
print(bool(value_2))
print(bool(value_3))
print(bool(value_4))
print(bool(value_5))


# Exercise 6 — Multiple assignment

a = 100
b = 200

a, b = b, a

print(a, b)


# Exercise 7 — Calculate total price

product_price = "24.99"
units = "3"

total = float(product_price) * int(units)

print(f"{total:.2f}")


# Exercise 8 — Employee dictionary

employee_name = "John"
employee_age = 28
employee_salary = 2500.50
employee_active = True

employee = {
    "name": employee_name,
    "age": employee_age,
    "salary": employee_salary,
    "active": employee_active
}

print(employee)


# Exercise 9 — Integer truncation

# int() truncates the decimal portion towards zero.
# It does not round to the nearest integer.

result = int(15.99)

print(result)


# Exercise 10 — Temperature conversion

def convert_temperature(celsius):
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


print(convert_temperature(25))

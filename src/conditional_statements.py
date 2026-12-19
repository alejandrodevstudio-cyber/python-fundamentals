"""Module 03: Conditional Statements. Educational reusable implementations."""

def classify_grade(score):
    if not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"

def classify_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    if age < 13:
        return "child"
    if age < 18:
        return "teenager"
    return "adult"

def classify_number(number):
    if number > 0:
        return "positive"
    if number < 0:
        return "negative"
    return "zero"

def order_is_valid(quantity, stock):
    return stock >= quantity > 0

def shipping_cost(total):
    if total < 0:
        raise ValueError("Total cannot be negative")
    return 0 if total >= 50 else 5

def is_leap_year(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

def largest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    if b >= c:
        return b
    return c

def login_status(valid_password, locked):
    if locked:
        return "locked"
    return "allowed" if valid_password else "denied"

"""Module 02: Operators And Expressions. Educational reusable implementations."""

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

def floor_divide(a, b):
    return a // b

def remainder(a, b):
    return a % b

def power(a, b):
    return a ** b

def is_even(number):
    return number % 2 == 0

def can_enter(age, has_ticket, is_banned):
    return age >= 18 and has_ticket and not is_banned

def calculate_final_price(price, discount, tax):
    """Educational float calculation; percentages are between 0 and 100."""
    if price < 0 or not 0 <= discount <= 100 or not 0 <= tax <= 100:
        raise ValueError("Invalid price or percentage")
    return round(price * (1 - discount / 100) * (1 + tax / 100), 2)

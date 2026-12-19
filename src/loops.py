"""Module 04: Loops. Educational reusable implementations."""

def sum_numbers(values):
    total = 0
    for value in values:
        total += value
    return total

def count_even(values):
    count = 0
    for value in values:
        if value % 2 == 0:
            count += 1
    return count

def frequency_count(values):
    counts = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    return counts

def multiplication_table(number, limit=10):
    if limit < 0:
        raise ValueError("Limit cannot be negative")
    return [number * i for i in range(1, limit + 1)]

def factorial(number):
    if not isinstance(number, int) or isinstance(number, bool) or number < 0:
        raise ValueError("Expected a non-negative integer")
    result = 1
    for i in range(2, number + 1):
        result *= i
    return result

def countdown(start):
    result = []
    while start >= 0:
        result.append(start)
        start -= 1
    return result

def first_match(values, target):
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1

def fibonacci(count):
    if count < 0:
        raise ValueError("Count cannot be negative")
    result = []
    a, b = 0, 1
    for _ in range(count):
        result.append(a)
        a, b = b, a + b
    return result

"""Module 12: Lambda Map And Filter. Educational reusable implementations."""

def square_all(numbers):
    return list(map(lambda x: x * x, numbers))

def keep_even(numbers):
    return list(filter(lambda x: x % 2 == 0, numbers))

def sort_by_length(words):
    return sorted(words, key=lambda word: len(word))

def transform_values(values, operation):
    return list(map(operation, values))

def filter_values(values, predicate):
    return list(filter(predicate, values))

"""Module 10: Sets. Educational reusable implementations."""

def combine(first, second):
    return set(first) | set(second)

def common_items(first, second):
    return set(first) & set(second)

def missing_items(required, available):
    return set(required) - set(available)

def exclusive_items(first, second):
    return set(first) ^ set(second)

def contains_all(required, available):
    return set(required) <= set(available)

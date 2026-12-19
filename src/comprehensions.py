"""Module 13: Comprehensions. Educational reusable implementations."""

def squares(numbers):
    return [x * x for x in numbers]

def positive_squares(numbers):
    return [x * x for x in numbers if x > 0]

def length_mapping(words):
    return {word: len(word) for word in words}

def unique_initials(words):
    return {word[0].casefold() for word in words if word}

def flatten(rows):
    return [item for row in rows for item in row]

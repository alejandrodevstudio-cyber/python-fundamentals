"""Module 06: Strings. Educational reusable implementations."""

def normalize_text(text):
    return " ".join(text.split()).casefold()

def reverse_text(text):
    return text[::-1]

def is_palindrome(text):
    cleaned = "".join(char for char in text.casefold() if char.isalnum())
    return cleaned == cleaned[::-1]

def word_count(text):
    return len(text.split())

def character_frequency(text):
    counts = {}
    for char in text:
        counts[char] = counts.get(char, 0) + 1
    return counts

def count_vowels(text):
    """Count the five unaccented English vowels, case-insensitively."""
    return sum(char in "aeiou" for char in text.casefold())

def remove_whitespace(text):
    return "".join(text.split())

def replace_text(text, old, new):
    return text.replace(old, new)

def truncate_text(text, limit):
    if limit < 0:
        raise ValueError("Limit cannot be negative")
    return text[:limit]

def initials(name):
    return "".join(part[0].upper() for part in name.split())

"""Module 07: Lists. Educational reusable implementations."""

def unique_items(items):
    """Remove duplicates from hashable items, preserving order."""
    return list(dict.fromkeys(items))

def sorted_numbers(items, descending=False):
    return sorted(items, reverse=descending)

def filter_positive(items):
    return [item for item in items if item > 0]

def find_index(items, target):
    try:
        return items.index(target)
    except ValueError:
        return -1

def chunk_list(items, size):
    if size <= 0:
        raise ValueError("Size must be positive")
    return [items[i:i + size] for i in range(0, len(items), size)]

"""Module 11: Enumerate And Zip. Educational reusable implementations."""

def indexed_items(items, start=0):
    return list(enumerate(items, start=start))

def pair_items(first, second):
    return list(zip(first, second, strict=True))

def build_mapping(keys, values):
    return dict(zip(keys, values, strict=True))

def matching_positions(items, target):
    return [index for index, item in enumerate(items) if item == target]

def pairwise_totals(first, second):
    return [a + b for a, b in zip(first, second, strict=True)]

"""Module 08: Tuples. Educational reusable implementations."""

def swap_pair(pair):
    first, second = pair
    return second, first

def point_distance(first, second):
    from math import hypot
    x1, y1 = first
    x2, y2 = second
    return hypot(x2 - x1, y2 - y1)

def unpack_record(record):
    name, age, active = record
    return {"name": name, "age": age, "active": active}

def tuple_bounds(values):
    if not values:
        raise ValueError("Empty tuple")
    return min(values), max(values)

def concatenate_tuples(first, second):
    return first + second

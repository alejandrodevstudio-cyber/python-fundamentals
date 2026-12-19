"""Module 09: Dictionaries. Educational reusable implementations."""

def count_items(items):
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts

def group_by_category(records):
    groups = {}
    for record in records:
        groups.setdefault(record["category"], []).append(record["name"])
    return groups

def merge_records(first, second):
    return {**first, **second}

def inventory_total(inventory):
    return sum(inventory.values())

def update_stock(inventory, product, change):
    result = inventory.copy()
    quantity = result.get(product, 0) + change
    if quantity < 0:
        raise ValueError("Insufficient stock")
    result[product] = quantity
    return result

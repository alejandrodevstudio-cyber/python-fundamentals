"""Module 17: Algorithms. Educational reusable implementations."""

def linear_search(items, target):
    for index, value in enumerate(items):
        if value == target:
            return index
    return -1


def binary_search(items, target):
    """Find a target in an ascending sorted sequence."""
    low, high = 0, len(items) - 1
    while low <= high:
        middle = (low + high) // 2
        if items[middle] == target:
            return middle
        if items[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1


def insertion_sort(items):
    result = list(items)
    for i in range(1, len(result)):
        value = result[i]
        j = i - 1
        while j >= 0 and result[j] > value:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = value
    return result


def two_sum(items, target):
    seen = {}
    for i, value in enumerate(items):
        if target - value in seen:
            return seen[target - value], i
        seen[value] = i
    return None


def gcd(a, b):
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a

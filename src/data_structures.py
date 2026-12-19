"""Module 18: Data Structures. Educational reusable implementations."""

from collections import deque
from dataclasses import dataclass


class Stack:
    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        return self._items.pop()


class Queue:
    def __init__(self):
        self._items = deque()

    def enqueue(self, value):
        self._items.append(value)

    def dequeue(self):
        return self._items.popleft()


@dataclass
class Node:
    value: object
    next: object = None


def linked_values(head):
    """Traverse an acyclic singly linked list."""
    result = []
    while head is not None:
        result.append(head.value)
        head = head.next
    return result


@dataclass
class TreeNode:
    value: object
    left: object = None
    right: object = None


def inorder(root):
    if root is None:
        return []
    return inorder(root.left) + [root.value] + inorder(root.right)


def breadth_first(graph, start):
    queue = deque([start])
    seen = {start}
    result = []
    while queue:
        node = queue.popleft()
        result.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    return result

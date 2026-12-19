"""Module 18: Data Structures — Solutions."""


# Exercise 1: Demonstrate a stack with a list.
stack = []
stack.append(1)
stack.append(2)
print(stack.pop())


# Exercise 2: Demonstrate a FIFO queue.
from collections import deque
queue = deque([1, 2])
print(queue.popleft())


# Exercise 3: Represent a linked record.
head = {"value": 1, "next": {"value": 2, "next": None}}
while head is not None:
    print(head["value"])
    head = head["next"]


# Exercise 4: Represent a binary tree.
tree = (2, (1, None, None), (3, None, None))
print(tree)


# Exercise 5: Represent graph adjacency.
graph = {"A": ["B", "C"], "B": [], "C": []}
print(graph["A"])

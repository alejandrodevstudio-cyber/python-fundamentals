"""Module 16: Object Oriented Programming — Solutions."""


# Exercise 1: Create a Product with stock.
from dataclasses import dataclass
@dataclass
class Product:
    name: str
    stock: int
print(Product("Pen", 3))


# Exercise 2: Create a counter with an increment method.
class Counter:
    def __init__(self):
        self.value = 0
    def increment(self):
        self.value += 1
counter = Counter()
counter.increment()
print(counter.value)


# Exercise 3: Create a rectangle area method.
class Rectangle:
    def __init__(self, width, height):
        self.width, self.height = width, height
    def area(self):
        return self.width * self.height
print(Rectangle(3, 4).area())


# Exercise 4: Demonstrate inheritance.
class Animal:
    def speak(self):
        return "sound"
class Dog(Animal):
    def speak(self):
        return "woof"
print(Dog().speak())


# Exercise 5: Demonstrate independent object state.
first = Counter()
second = Counter()
first.increment()
print(first.value, second.value)

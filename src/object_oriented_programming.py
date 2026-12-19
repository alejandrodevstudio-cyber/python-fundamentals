"""Module 16: Object Oriented Programming. Educational reusable implementations."""

from dataclasses import dataclass


@dataclass
class Product:
    name: str
    price_cents: int
    stock: int = 0

    def __post_init__(self):
        if self.price_cents < 0 or self.stock < 0:
            raise ValueError("Negative price or stock")

    def sell(self, quantity):
        if quantity <= 0 or quantity > self.stock:
            raise ValueError("Invalid quantity")
        self.stock -= quantity
        return quantity * self.price_cents


class Counter:
    def __init__(self):
        self._value = 0

    @property
    def value(self):
        return self._value

    def increment(self):
        self._value += 1
        return self._value


class Rectangle:
    def __init__(self, width, height):
        if width < 0 or height < 0:
            raise ValueError("Negative dimension")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

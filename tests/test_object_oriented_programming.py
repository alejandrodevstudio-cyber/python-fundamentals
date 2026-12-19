"""Unit tests for Object Oriented Programming."""
import unittest
from src import object_oriented_programming as module


class TestObjectOrientedProgramming(unittest.TestCase):

    def test_01_product(self):
        self.assertEqual(module.Product("Pen", 100).stock, 0)

    def test_02_negative_price(self):
        with self.assertRaises(ValueError):
            module.Product("Pen", -1)

    def test_03_negative_stock(self):
        with self.assertRaises(ValueError):
            module.Product("Pen", 100, -1)

    def test_04_sell_total(self):
        p = module.Product("Pen", 100, 5)
        self.assertEqual(p.sell(2), 200)

    def test_05_sell_stock(self):
        p = module.Product("Pen", 100, 5)
        p.sell(5)
        self.assertEqual(p.stock, 0)

    def test_06_sell_invalid(self):
        p = module.Product("Pen", 100, 1)
        with self.assertRaises(ValueError):
            p.sell(2)
        self.assertEqual(p.stock, 1)

    def test_07_sell_zero(self):
        with self.assertRaises(ValueError):
            module.Product("Pen", 100, 1).sell(0)

    def test_08_counter_initial(self):
        self.assertEqual(module.Counter().value, 0)

    def test_09_counter_increment(self):
        c = module.Counter()
        self.assertEqual(c.increment(), 1)
        self.assertEqual(c.increment(), 2)

    def test_10_counter_independent(self):
        a, b = module.Counter(), module.Counter()
        a.increment()
        self.assertEqual(b.value, 0)

    def test_11_rectangle(self):
        self.assertEqual(module.Rectangle(3, 4).area(), 12)

    def test_12_rectangle_zero(self):
        self.assertEqual(module.Rectangle(0, 4).area(), 0)

    def test_13_rectangle_invalid(self):
        with self.assertRaises(ValueError):
            module.Rectangle(-1, 4)

    def test_14_square(self):
        self.assertEqual(module.Square(5).area(), 25)

    def test_15_inheritance(self):
        self.assertIsInstance(module.Square(2), module.Rectangle)


if __name__ == "__main__":
    unittest.main()

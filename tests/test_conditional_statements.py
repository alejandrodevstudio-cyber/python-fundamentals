"""Unit tests for Conditional Statements."""
import unittest
from src import conditional_statements as module


class TestConditionalStatements(unittest.TestCase):

    def test_01_classify_grade(self):
        self.assertEqual(module.classify_grade(90,), "A")

    def test_02_classify_grade(self):
        self.assertEqual(module.classify_grade(80,), "B")

    def test_03_classify_grade(self):
        self.assertEqual(module.classify_grade(70,), "C")

    def test_04_classify_grade(self):
        self.assertEqual(module.classify_grade(60,), "D")

    def test_05_classify_grade(self):
        self.assertEqual(module.classify_grade(59,), "F")

    def test_06_classify_grade(self):
        with self.assertRaises(ValueError):
            module.classify_grade(101,)

    def test_07_classify_age(self):
        self.assertEqual(module.classify_age(17,), "teenager")

    def test_08_classify_age(self):
        self.assertEqual(module.classify_age(18,), "adult")

    def test_09_classify_number(self):
        self.assertEqual(module.classify_number(0,), "zero")

    def test_10_order_is_valid(self):
        self.assertEqual(module.order_is_valid(4, 3), False)

    def test_11_shipping_cost(self):
        self.assertEqual(module.shipping_cost(50,), 0)

    def test_12_shipping_cost(self):
        self.assertEqual(module.shipping_cost(49,), 5)

    def test_13_is_leap_year(self):
        self.assertEqual(module.is_leap_year(1900,), False)

    def test_14_is_leap_year(self):
        self.assertEqual(module.is_leap_year(2000,), True)

    def test_15_largest_of_three(self):
        self.assertEqual(module.largest_of_three(3, 3, 1), 3)


if __name__ == "__main__":
    unittest.main()

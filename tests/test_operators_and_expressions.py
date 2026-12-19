"""Unit tests for Operators And Expressions."""
import unittest
from src import operators_and_expressions as module


class TestOperatorsAndExpressions(unittest.TestCase):

    def test_01_add(self):
        self.assertEqual(module.add(2, 3), 5)

    def test_02_subtract(self):
        self.assertEqual(module.subtract(3, 5), -2)

    def test_03_multiply(self):
        self.assertEqual(module.multiply(7, 0), 0)

    def test_04_divide(self):
        self.assertEqual(module.divide(10, 4), 2.5)

    def test_05_floor_divide(self):
        self.assertEqual(module.floor_divide(-10, 4), -3)

    def test_06_remainder(self):
        self.assertEqual(module.remainder(17, 5), 2)

    def test_07_power(self):
        self.assertEqual(module.power(2, 5), 32)

    def test_08_is_even(self):
        self.assertEqual(module.is_even(38,), True)

    def test_09_is_even(self):
        self.assertEqual(module.is_even(-3,), False)

    def test_10_can_enter(self):
        self.assertEqual(module.can_enter(18, True, False), True)

    def test_11_can_enter(self):
        self.assertEqual(module.can_enter(17, True, False), False)

    def test_12_can_enter(self):
        self.assertEqual(module.can_enter(22, False, False), False)

    def test_13_can_enter(self):
        self.assertEqual(module.can_enter(22, True, True), False)

    def test_14_calculate_final_price(self):
        self.assertEqual(module.calculate_final_price(100, 20, 21), 96.8)

    def test_15_divide(self):
        with self.assertRaises(ZeroDivisionError):
            module.divide(1, 0)


if __name__ == "__main__":
    unittest.main()

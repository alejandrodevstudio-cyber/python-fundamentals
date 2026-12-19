"""Unit tests for Loops."""
import unittest
from src import loops as module


class TestLoops(unittest.TestCase):

    def test_01_sum_numbers(self):
        self.assertEqual(module.sum_numbers([1, 2, 3],), 6)

    def test_02_sum_numbers(self):
        self.assertEqual(module.sum_numbers([],), 0)

    def test_03_count_even(self):
        self.assertEqual(module.count_even([0, -2, 3, 4],), 3)

    def test_04_frequency_count(self):
        self.assertEqual(module.frequency_count(["a", "b", "a"],), {"a": 2, "b": 1})

    def test_05_frequency_count(self):
        self.assertEqual(module.frequency_count([],), {})

    def test_06_multiplication_table(self):
        self.assertEqual(module.multiplication_table(3, 4), [3, 6, 9, 12])

    def test_07_multiplication_table(self):
        self.assertEqual(module.multiplication_table(3, 0), [])

    def test_08_factorial(self):
        self.assertEqual(module.factorial(5,), 120)

    def test_09_factorial(self):
        self.assertEqual(module.factorial(0,), 1)

    def test_10_factorial(self):
        with self.assertRaises(ValueError):
            module.factorial(-1,)

    def test_11_countdown(self):
        self.assertEqual(module.countdown(3,), [3, 2, 1, 0])

    def test_12_first_match(self):
        self.assertEqual(module.first_match([4, 2, 2], 2), 1)

    def test_13_first_match(self):
        self.assertEqual(module.first_match([], 2), -1)

    def test_14_fibonacci(self):
        self.assertEqual(module.fibonacci(7,), [0, 1, 1, 2, 3, 5, 8])

    def test_15_fibonacci(self):
        self.assertEqual(module.fibonacci(0,), [])


if __name__ == "__main__":
    unittest.main()

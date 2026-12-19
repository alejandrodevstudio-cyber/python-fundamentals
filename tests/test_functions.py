"""Unit tests for Functions."""
import unittest
from src import functions as module


class TestFunctions(unittest.TestCase):

    def test_01_greet(self):
        self.assertEqual(module.greet("Alex",), "Hello, Alex!")

    def test_02_greet(self):
        self.assertEqual(module.greet("Alex", greeting="Hi"), "Hi, Alex!")

    def test_03_rectangle_area(self):
        self.assertEqual(module.rectangle_area(3, 4), 12)

    def test_04_rectangle_area(self):
        self.assertEqual(module.rectangle_area(0, 4), 0)

    def test_05_rectangle_area(self):
        with self.assertRaises(ValueError):
            module.rectangle_area(-1, 4)

    def test_06_average(self):
        self.assertEqual(module.average(2, 4, 6), 4.0)

    def test_07_average(self):
        with self.assertRaises(ValueError):
            module.average()

    def test_08_build_profile(self):
        self.assertEqual(module.build_profile("Alex", age=25), {"name": "Alex", "age": 25})

    def test_09_build_profile(self):
        self.assertEqual(module.build_profile("Alex",), {"name": "Alex"})

    def test_10_apply_operation(self):
        self.assertEqual(module.apply_operation(5, lambda x: x * 2), 10)

    def test_11_make_multiplier(self):
        self.assertEqual(module.make_multiplier(3,)(4), 12)

    def test_12_min_max(self):
        self.assertEqual(module.min_max([9, 2, 7],), (2, 9))

    def test_13_min_max(self):
        self.assertEqual(module.min_max(iter([4, 1]),), (1, 4))

    def test_14_min_max(self):
        with self.assertRaises(ValueError):
            module.min_max([],)

    def test_15_convert_temperature(self):
        self.assertEqual(module.convert_temperature(0,), 32.0)


if __name__ == "__main__":
    unittest.main()

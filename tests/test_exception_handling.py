"""Unit tests for Exception Handling."""
import unittest
from src import exception_handling as module


class TestExceptionHandling(unittest.TestCase):

    def test_01_parse_integer(self):
        self.assertEqual(module.parse_integer("42",), 42)

    def test_02_parse_integer(self):
        self.assertEqual(module.parse_integer("x", -1), -1)

    def test_03_parse_integer(self):
        self.assertEqual(module.parse_integer(None,), None)

    def test_04_safe_divide(self):
        self.assertEqual(module.safe_divide(8, 2), 4.0)

    def test_05_safe_divide(self):
        self.assertEqual(module.safe_divide(1, 0), None)

    def test_06_safe_divide(self):
        with self.assertRaises(TypeError):
            module.safe_divide("x", 2)

    def test_07_require_positive(self):
        self.assertEqual(module.require_positive(2,), 2)

    def test_08_require_positive(self):
        with self.assertRaises(ValueError):
            module.require_positive(0,)

    def test_09_require_positive(self):
        with self.assertRaises(ValueError):
            module.require_positive(-3,)

    def test_10_lookup(self):
        self.assertEqual(module.lookup({"x": 1}, "x"), 1)

    def test_11_lookup(self):
        self.assertEqual(module.lookup({}, "x", 0), 0)

    def test_12_lookup(self):
        self.assertEqual(module.lookup({"x": None}, "x", 0), None)

    def test_13_parse_all(self):
        self.assertEqual(module.parse_all(["1", "x", None, "2"],), ([1,2], ["x",None]))

    def test_14_parse_all(self):
        self.assertEqual(module.parse_all([],), ([],[]))

    def test_15_parse_all(self):
        self.assertEqual(module.parse_all(["-2", "0"],), ([-2,0],[]))


if __name__ == "__main__":
    unittest.main()

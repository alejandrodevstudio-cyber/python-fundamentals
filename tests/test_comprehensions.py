"""Unit tests for Comprehensions."""
import unittest
from src import comprehensions as module


class TestComprehensions(unittest.TestCase):

    def test_01_squares(self):
        self.assertEqual(module.squares([-2,0,3],), [4,0,9])

    def test_02_squares(self):
        self.assertEqual(module.squares([], ), [])

    def test_03_squares(self):
        self.assertEqual(module.squares(range(3),), [0,1,4])

    def test_04_positive_squares(self):
        self.assertEqual(module.positive_squares([-2,0,3],), [9])

    def test_05_positive_squares(self):
        self.assertEqual(module.positive_squares([-1,0],), [])

    def test_06_positive_squares(self):
        self.assertEqual(module.positive_squares([2,3],), [4,9])

    def test_07_length_mapping(self):
        self.assertEqual(module.length_mapping(["a","abc"],), {"a":1,"abc":3})

    def test_08_length_mapping(self):
        self.assertEqual(module.length_mapping(["a","a"],), {"a":1})

    def test_09_length_mapping(self):
        self.assertEqual(module.length_mapping([], ), {})

    def test_10_unique_initials(self):
        self.assertEqual(module.unique_initials(["Ada","alex","Bob",""],), {"a","b"})

    def test_11_unique_initials(self):
        self.assertEqual(module.unique_initials([""],), set())

    def test_12_unique_initials(self):
        self.assertEqual(module.unique_initials([], ), set())

    def test_13_flatten(self):
        self.assertEqual(module.flatten([[1,2],[],[3]],), [1,2,3])

    def test_14_flatten(self):
        self.assertEqual(module.flatten([], ), [])

    def test_15_flatten(self):
        self.assertEqual(module.flatten([["a"],["b"]],), ["a","b"])


if __name__ == "__main__":
    unittest.main()

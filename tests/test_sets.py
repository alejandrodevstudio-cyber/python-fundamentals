"""Unit tests for Sets."""
import unittest
from src import sets as module


class TestSets(unittest.TestCase):

    def test_01_combine(self):
        self.assertEqual(module.combine([1, 2], [2, 3]), {1, 2, 3})

    def test_02_combine(self):
        self.assertEqual(module.combine([], []), set())

    def test_03_combine(self):
        self.assertEqual(module.combine([1, 1], []), {1})

    def test_04_common_items(self):
        self.assertEqual(module.common_items([1, 2], [2, 3]), {2})

    def test_05_common_items(self):
        self.assertEqual(module.common_items([1], [2]), set())

    def test_06_common_items(self):
        self.assertEqual(module.common_items([], [1]), set())

    def test_07_missing_items(self):
        self.assertEqual(module.missing_items([1, 2], [2, 3]), {1})

    def test_08_missing_items(self):
        self.assertEqual(module.missing_items([1], [1]), set())

    def test_09_missing_items(self):
        self.assertEqual(module.missing_items([1], []), {1})

    def test_10_exclusive_items(self):
        self.assertEqual(module.exclusive_items([1, 2], [2, 3]), {1, 3})

    def test_11_exclusive_items(self):
        self.assertEqual(module.exclusive_items([1], [1]), set())

    def test_12_exclusive_items(self):
        self.assertEqual(module.exclusive_items([], [2]), {2})

    def test_13_contains_all(self):
        self.assertEqual(module.contains_all([1], [1, 2]), True)

    def test_14_contains_all(self):
        self.assertEqual(module.contains_all([1, 3], [1, 2]), False)

    def test_15_contains_all(self):
        self.assertEqual(module.contains_all([], []), True)


if __name__ == "__main__":
    unittest.main()

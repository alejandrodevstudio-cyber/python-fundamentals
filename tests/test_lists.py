"""Unit tests for Lists."""
import unittest
from src import lists as module


class TestLists(unittest.TestCase):

    def test_01_unique_items(self):
        self.assertEqual(module.unique_items([3, 1, 3, 2],), [3, 1, 2])

    def test_02_unique_items(self):
        self.assertEqual(module.unique_items([],), [])

    def test_03_unique_items(self):
        self.assertEqual(module.unique_items(["a", "a"],), ["a"])

    def test_04_sorted_numbers(self):
        self.assertEqual(module.sorted_numbers([3, -1, 2],), [-1, 2, 3])

    def test_05_sorted_numbers(self):
        self.assertEqual(module.sorted_numbers([3, 1, 2], True), [3, 2, 1])

    def test_06_sorted_numbers(self):
        self.assertEqual(module.sorted_numbers([],), [])

    def test_07_filter_positive(self):
        self.assertEqual(module.filter_positive([-2, 0, 3],), [3])

    def test_08_filter_positive(self):
        self.assertEqual(module.filter_positive([], ), [])

    def test_09_filter_positive(self):
        self.assertEqual(module.filter_positive([-1, 0],), [])

    def test_10_find_index(self):
        self.assertEqual(module.find_index([4, 5, 4], 4), 0)

    def test_11_find_index(self):
        self.assertEqual(module.find_index([4, 5], 5), 1)

    def test_12_find_index(self):
        self.assertEqual(module.find_index([], 5), -1)

    def test_13_chunk_list(self):
        self.assertEqual(module.chunk_list([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_14_chunk_list(self):
        self.assertEqual(module.chunk_list([], 3), [])

    def test_15_chunk_list(self):
        with self.assertRaises(ValueError):
            module.chunk_list([1], 0)


if __name__ == "__main__":
    unittest.main()

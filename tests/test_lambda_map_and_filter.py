"""Unit tests for Lambda Map And Filter."""
import unittest
from src import lambda_map_and_filter as module


class TestLambdaMapAndFilter(unittest.TestCase):

    def test_01_square_all(self):
        self.assertEqual(module.square_all([-2, 0, 3],), [4,0,9])

    def test_02_square_all(self):
        self.assertEqual(module.square_all([], ), [])

    def test_03_square_all(self):
        self.assertEqual(module.square_all(range(3),), [0,1,4])

    def test_04_keep_even(self):
        self.assertEqual(module.keep_even([-2, -1, 0, 3],), [-2,0])

    def test_05_keep_even(self):
        self.assertEqual(module.keep_even([], ), [])

    def test_06_keep_even(self):
        self.assertEqual(module.keep_even([1,3],), [])

    def test_07_sort_by_length(self):
        self.assertEqual(module.sort_by_length(["long", "a", "bb"],), ["a","bb","long"])

    def test_08_sort_by_length(self):
        self.assertEqual(module.sort_by_length(["b", "a"],), ["b","a"])

    def test_09_sort_by_length(self):
        self.assertEqual(module.sort_by_length([], ), [])

    def test_10_transform_values(self):
        self.assertEqual(module.transform_values([1,2], lambda x: x+1), [2,3])

    def test_11_transform_values(self):
        self.assertEqual(module.transform_values(["a"], str.upper), ["A"])

    def test_12_transform_values(self):
        self.assertEqual(module.transform_values([], str.upper), [])

    def test_13_filter_values(self):
        self.assertEqual(module.filter_values([1,2,3], lambda x: x>1), [2,3])

    def test_14_filter_values(self):
        self.assertEqual(module.filter_values([0,1,""], None), [1])

    def test_15_filter_values(self):
        self.assertEqual(module.filter_values([], bool), [])


if __name__ == "__main__":
    unittest.main()

"""Unit tests for Enumerate And Zip."""
import unittest
from src import enumerate_and_zip as module


class TestEnumerateAndZip(unittest.TestCase):

    def test_01_indexed_items(self):
        self.assertEqual(module.indexed_items(["a", "b"],), [(0,"a"),(1,"b")])

    def test_02_indexed_items(self):
        self.assertEqual(module.indexed_items(["a"], 1), [(1,"a")])

    def test_03_indexed_items(self):
        self.assertEqual(module.indexed_items([], ), [])

    def test_04_pair_items(self):
        self.assertEqual(module.pair_items([1, 2], ["a", "b"]), [(1,"a"),(2,"b")])

    def test_05_pair_items(self):
        self.assertEqual(module.pair_items([], []), [])

    def test_06_pair_items(self):
        with self.assertRaises(ValueError):
            module.pair_items([1], [])

    def test_07_build_mapping(self):
        self.assertEqual(module.build_mapping(["a", "b"], [1, 2]), {"a":1,"b":2})

    def test_08_build_mapping(self):
        self.assertEqual(module.build_mapping(["a", "a"], [1, 2]), {"a":2})

    def test_09_build_mapping(self):
        with self.assertRaises(ValueError):
            module.build_mapping([], [1])

    def test_10_matching_positions(self):
        self.assertEqual(module.matching_positions(["a", "b", "a"], "a"), [0,2])

    def test_11_matching_positions(self):
        self.assertEqual(module.matching_positions([], "a"), [])

    def test_12_matching_positions(self):
        self.assertEqual(module.matching_positions([1], 2), [])

    def test_13_pairwise_totals(self):
        self.assertEqual(module.pairwise_totals([1,2], [3,4]), [4,6])

    def test_14_pairwise_totals(self):
        self.assertEqual(module.pairwise_totals([], []), [])

    def test_15_pairwise_totals(self):
        with self.assertRaises(ValueError):
            module.pairwise_totals([1], [2,3])


if __name__ == "__main__":
    unittest.main()

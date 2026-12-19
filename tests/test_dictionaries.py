"""Unit tests for Dictionaries."""
import unittest
from src import dictionaries as module


class TestDictionaries(unittest.TestCase):

    def test_01_count_items(self):
        self.assertEqual(module.count_items(["a", "b", "a"],), {"a": 2, "b": 1})

    def test_02_count_items(self):
        self.assertEqual(module.count_items([],), {})

    def test_03_count_items(self):
        self.assertEqual(module.count_items([0, 0],), {0: 2})

    def test_04_group_by_category(self):
        self.assertEqual(module.group_by_category([{"category":"A","name":"x"},{"category":"A","name":"y"}],), {"A":["x","y"]})

    def test_05_group_by_category(self):
        self.assertEqual(module.group_by_category([],), {})

    def test_06_group_by_category(self):
        with self.assertRaises(KeyError):
            module.group_by_category([{"name":"x"}],)

    def test_07_merge_records(self):
        self.assertEqual(module.merge_records({"x":1},{"x":2}), {"x":2})

    def test_08_merge_records(self):
        self.assertEqual(module.merge_records({"x":1},{"y":2}), {"x":1,"y":2})

    def test_09_merge_records(self):
        self.assertEqual(module.merge_records({}, {}), {})

    def test_10_inventory_total(self):
        self.assertEqual(module.inventory_total({"a":2,"b":3},), 5)

    def test_11_inventory_total(self):
        self.assertEqual(module.inventory_total({},), 0)

    def test_12_update_stock(self):
        self.assertEqual(module.update_stock({"a":3}, "a", -2), {"a":1})

    def test_13_update_stock(self):
        self.assertEqual(module.update_stock({}, "a", 4), {"a":4})

    def test_14_update_stock(self):
        with self.assertRaises(ValueError):
            module.update_stock({"a":1}, "a", -2)

    def test_15_update_stock(self):
        self.assertEqual(module.update_stock({"a":1}, "a", -1), {"a":0})


if __name__ == "__main__":
    unittest.main()

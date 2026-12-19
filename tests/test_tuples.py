"""Unit tests for Tuples."""
import unittest
from src import tuples as module


class TestTuples(unittest.TestCase):

    def test_01_swap_pair(self):
        self.assertEqual(module.swap_pair((1, 2),), (2, 1))

    def test_02_swap_pair(self):
        self.assertEqual(module.swap_pair(("a", "b"),), ("b", "a"))

    def test_03_swap_pair(self):
        with self.assertRaises(ValueError):
            module.swap_pair((1,),)

    def test_04_point_distance(self):
        self.assertEqual(module.point_distance((0, 0), (3, 4)), 5.0)

    def test_05_point_distance(self):
        self.assertEqual(module.point_distance((2, 2), (2, 2)), 0.0)

    def test_06_point_distance(self):
        self.assertEqual(module.point_distance((-3, 0), (0, 4)), 5.0)

    def test_07_unpack_record(self):
        self.assertEqual(module.unpack_record(("Ada", 30, True),), {"name": "Ada", "age": 30, "active": True})

    def test_08_unpack_record(self):
        with self.assertRaises(ValueError):
            module.unpack_record(("Ada",),)

    def test_09_unpack_record(self):
        self.assertEqual(module.unpack_record(("Jo", 0, False),), {"name": "Jo", "age": 0, "active": False})

    def test_10_tuple_bounds(self):
        self.assertEqual(module.tuple_bounds((5, 1, 9),), (1, 9))

    def test_11_tuple_bounds(self):
        self.assertEqual(module.tuple_bounds((7,),), (7, 7))

    def test_12_tuple_bounds(self):
        with self.assertRaises(ValueError):
            module.tuple_bounds((),)

    def test_13_concatenate_tuples(self):
        self.assertEqual(module.concatenate_tuples((1,), (2, 3)), (1, 2, 3))

    def test_14_concatenate_tuples(self):
        self.assertEqual(module.concatenate_tuples((), (2,)), (2,))

    def test_15_concatenate_tuples(self):
        self.assertEqual(module.concatenate_tuples((), ()), ())


if __name__ == "__main__":
    unittest.main()

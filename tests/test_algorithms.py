"""Unit tests for Algorithms."""
import unittest
from src import algorithms as module


class TestAlgorithms(unittest.TestCase):

    def test_01_linear_search(self):
        self.assertEqual(module.linear_search([3,1,3],3), 0)

    def test_02_linear_search(self):
        self.assertEqual(module.linear_search([],1), -1)

    def test_03_linear_search(self):
        self.assertEqual(module.linear_search([1,2],9), -1)

    def test_04_binary_search(self):
        self.assertEqual(module.binary_search([1,3,5],5), 2)

    def test_05_binary_search(self):
        self.assertEqual(module.binary_search([],1), -1)

    def test_06_binary_search(self):
        self.assertEqual(module.binary_search([1,3,5],2), -1)

    def test_07_insertion_sort(self):
        self.assertEqual(module.insertion_sort([3,1,2,1],), [1,1,2,3])

    def test_08_insertion_sort(self):
        self.assertEqual(module.insertion_sort([],), [])

    def test_09_insertion_sort(self):
        self.assertEqual(module.insertion_sort([-1,-3,0],), [-3,-1,0])

    def test_10_two_sum(self):
        self.assertEqual(module.two_sum([2,7,11],9), (0,1))

    def test_11_two_sum(self):
        self.assertEqual(module.two_sum([3,3],6), (0,1))

    def test_12_two_sum(self):
        self.assertEqual(module.two_sum([1],2), None)

    def test_13_gcd(self):
        self.assertEqual(module.gcd(48,18), 6)

    def test_14_gcd(self):
        self.assertEqual(module.gcd(-8,12), 4)

    def test_15_gcd(self):
        self.assertEqual(module.gcd(0,0), 0)


if __name__ == "__main__":
    unittest.main()

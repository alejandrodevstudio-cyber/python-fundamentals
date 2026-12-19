import unittest
from src.automated_testing import clamp, shipping_fee, parse_flag

class TestAutomatedTesting(unittest.TestCase):
    def test_clamp_inside(self): self.assertEqual(clamp(5, 0, 10), 5)
    def test_clamp_below(self): self.assertEqual(clamp(-1, 0, 10), 0)
    def test_clamp_above(self): self.assertEqual(clamp(11, 0, 10), 10)
    def test_clamp_equal(self): self.assertEqual(clamp(2, 1, 1), 1)
    def test_clamp_invalid(self):
        with self.assertRaises(ValueError): clamp(3, 5, 1)
    def test_shipping_below(self): self.assertEqual(shipping_fee(49), 5)
    def test_shipping_boundary(self): self.assertEqual(shipping_fee(50), 0)
    def test_shipping_above(self): self.assertEqual(shipping_fee(51), 0)
    def test_shipping_invalid(self):
        with self.assertRaises(ValueError): shipping_fee(-1)
    def test_flag_true(self): self.assertTrue(parse_flag(' TRUE '))
    def test_flag_false(self): self.assertFalse(parse_flag('false'))
    def test_flag_invalid(self):
        with self.assertRaises(ValueError): parse_flag('yes')

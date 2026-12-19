
import unittest

from src.variables_and_types import (
    get_data_type,
    convert_to_integer,
    convert_to_float,
    convert_to_string,
    convert_to_boolean,
    create_user_profile,
    calculate_total_price,
    swap_values
)


class TestVariablesAndTypes(unittest.TestCase):

    def test_integer_type(self):
        self.assertEqual(get_data_type(10), "int")

    def test_float_type(self):
        self.assertEqual(get_data_type(10.5), "float")

    def test_string_type(self):
        self.assertEqual(get_data_type("Python"), "str")

    def test_boolean_type(self):
        self.assertEqual(get_data_type(True), "bool")

    def test_none_type(self):
        self.assertEqual(get_data_type(None), "NoneType")

    def test_list_type(self):
        self.assertEqual(get_data_type([1, 2, 3]), "list")

    def test_dictionary_type(self):
        self.assertEqual(get_data_type({"name": "Alex"}), "dict")

    def test_tuple_type(self):
        self.assertEqual(get_data_type((1, 2)), "tuple")

    def test_set_type(self):
        self.assertEqual(get_data_type({1, 2}), "set")

    def test_string_to_integer(self):
        self.assertEqual(convert_to_integer("25"), 25)

    def test_float_to_integer(self):
        self.assertEqual(convert_to_integer(12.9), 12)

    def test_string_to_float(self):
        self.assertEqual(convert_to_float("19.99"), 19.99)

    def test_integer_to_float(self):
        self.assertEqual(convert_to_float(10), 10.0)

    def test_integer_to_string(self):
        self.assertEqual(convert_to_string(100), "100")

    def test_boolean_to_string(self):
        self.assertEqual(convert_to_string(True), "True")

    def test_zero_to_boolean(self):
        self.assertFalse(convert_to_boolean(0))

    def test_positive_to_boolean(self):
        self.assertTrue(convert_to_boolean(10))

    def test_empty_string_to_boolean(self):
        self.assertFalse(convert_to_boolean(""))

    def test_non_empty_string_to_boolean(self):
        self.assertTrue(convert_to_boolean("Python"))

    def test_none_to_boolean(self):
        self.assertFalse(convert_to_boolean(None))

    def test_create_user_profile(self):
        expected = {
            "name": "Alex",
            "age": 30,
            "is_active": True
        }

        self.assertEqual(
            create_user_profile("Alex", 30, True),
            expected
        )

    def test_calculate_total_price(self):
        self.assertAlmostEqual(
            calculate_total_price(19.99, 3),
            59.97
        )

    def test_swap_values(self):
        self.assertEqual(
            swap_values("Python", "SQL"),
            ("SQL", "Python")
        )

    def test_invalid_integer_conversion(self):
        with self.assertRaises(ValueError):
            convert_to_integer("Python")

    def test_invalid_float_conversion(self):
        with self.assertRaises(ValueError):
            convert_to_float("Hello")


if __name__ == "__main__":
    unittest.main()

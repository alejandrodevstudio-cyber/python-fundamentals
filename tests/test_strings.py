"""Unit tests for Strings."""
import unittest
from src import strings as module


class TestStrings(unittest.TestCase):

    def test_01_normalize_text(self):
        self.assertEqual(module.normalize_text("  Hello   WORLD  ",), "hello world")

    def test_02_normalize_text(self):
        self.assertEqual(module.normalize_text("Straße",), "strasse")

    def test_03_reverse_text(self):
        self.assertEqual(module.reverse_text("Python",), "nohtyP")

    def test_04_is_palindrome(self):
        self.assertEqual(module.is_palindrome("A man, a plan, a canal: Panama!",), True)

    def test_05_is_palindrome(self):
        self.assertEqual(module.is_palindrome("Python",), False)

    def test_06_word_count(self):
        self.assertEqual(module.word_count("one  two\nthree",), 3)

    def test_07_word_count(self):
        self.assertEqual(module.word_count("",), 0)

    def test_08_character_frequency(self):
        self.assertEqual(module.character_frequency("aba",), {"a": 2, "b": 1})

    def test_09_count_vowels(self):
        self.assertEqual(module.count_vowels("Education",), 5)

    def test_10_remove_whitespace(self):
        self.assertEqual(module.remove_whitespace("a b\tc",), "abc")

    def test_11_replace_text(self):
        self.assertEqual(module.replace_text("hello hello", "hello", "hi"), "hi hi")

    def test_12_truncate_text(self):
        self.assertEqual(module.truncate_text("Python", 3), "Pyt")

    def test_13_truncate_text(self):
        with self.assertRaises(ValueError):
            module.truncate_text("Python", -1)

    def test_14_initials(self):
        self.assertEqual(module.initials("  Ada Lovelace ",), "AL")

    def test_15_initials(self):
        self.assertEqual(module.initials("",), "")


if __name__ == "__main__":
    unittest.main()

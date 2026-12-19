"""Unit tests for File Handling."""
import unittest
from src import file_handling as module


class TestFileHandling(unittest.TestCase):

    def setUp(self):
        from tempfile import TemporaryDirectory
        from pathlib import Path
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.path = Path(self.temp.name) / "sample"

    def test_01_write_text(self):
        self.assertEqual(module.write_text(self.path, "hello"), 5)

    def test_02_read_text(self):
        module.write_text(self.path, "España")
        self.assertEqual(module.read_text(self.path), "España")

    def test_03_empty_text(self):
        module.write_text(self.path, "")
        self.assertEqual(module.read_text(self.path), "")

    def test_04_overwrite(self):
        module.write_text(self.path, "long")
        module.write_text(self.path, "x")
        self.assertEqual(module.read_text(self.path), "x")

    def test_05_missing_text(self):
        with self.assertRaises(FileNotFoundError):
            module.read_text(self.path)

    def test_06_json_dict(self):
        module.write_json(self.path, {"name": "Ada", "active": True})
        self.assertEqual(module.read_json(self.path), {"name": "Ada", "active": True})

    def test_07_json_list(self):
        module.write_json(self.path, [1, None, 2])
        self.assertEqual(module.read_json(self.path), [1, None, 2])

    def test_08_json_unicode(self):
        module.write_json(self.path, "España")
        self.assertEqual(module.read_json(self.path), "España")

    def test_09_json_invalid(self):
        module.write_text(self.path, "{")
        with self.assertRaises(ValueError):
            module.read_json(self.path)

    def test_10_json_missing(self):
        with self.assertRaises(FileNotFoundError):
            module.read_json(self.path)

    def test_11_csv_rows(self):
        module.write_text(self.path, "name,age\nAda,30\n")
        self.assertEqual(module.read_csv(self.path), [{"name": "Ada", "age": "30"}])

    def test_12_csv_empty(self):
        module.write_text(self.path, "")
        self.assertEqual(module.read_csv(self.path), [])

    def test_13_csv_header(self):
        module.write_text(self.path, "name,age\n")
        self.assertEqual(module.read_csv(self.path), [])

    def test_14_csv_quotes(self):
        module.write_text(self.path, 'name\n"Doe, Jane"\n')
        self.assertEqual(module.read_csv(self.path), [{"name": "Doe, Jane"}])

    def test_15_csv_missing(self):
        with self.assertRaises(FileNotFoundError):
            module.read_csv(self.path)


if __name__ == "__main__":
    unittest.main()

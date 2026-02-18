"""
Unit tests for storage module.
"""

import unittest
import os
import json
from src.storage import load_data, save_data


class TestStorage(unittest.TestCase):

    def test_load_nonexistent_file(self):
        data = load_data("data/nonexistent.json")
        self.assertEqual(data, [])

    def test_load_invalid_json(self):
        file_path = "data/invalid.json"
        with open(file_path, "w", encoding="utf-8") as file:
            file.write("invalid json")

        data = load_data(file_path)
        self.assertEqual(data, [])

        os.remove(file_path)

    def test_save_and_load_data(self):
        file_path = "data/test_storage.json"
        test_data = [{"key": "value"}]

        save_data(file_path, test_data)
        loaded_data = load_data(file_path)

        self.assertEqual(test_data, loaded_data)

        os.remove(file_path)


if __name__ == "__main__":
    unittest.main()

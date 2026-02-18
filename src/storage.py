"""
Module responsible for file persistence operations.
Handles reading and writing JSON files safely.
"""

import json
import os


def load_data(file_path):
    """
    Load data from a JSON file.
    Returns an empty list if file does not exist or is invalid.
    """
    if not os.path.exists(file_path):
        print(f"File {file_path} does not exist. Creating new file.")
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print(f"Error reading file {file_path}: {error}")
        return []


def save_data(file_path, data):
    """
    Save data to a JSON file.
    """
    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
    except OSError as error:
        print(f"Error writing file {file_path}: {error}")

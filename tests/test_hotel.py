"""
Unit tests for Hotel class.
"""

import unittest
import os
import json
from src.hotel import Hotel


HOTEL_FILE = "data/hotels.json"


class TestHotel(unittest.TestCase):

    def setUp(self):
        """
        Reset hotel file before each test.
        """
        with open(HOTEL_FILE, "w", encoding="utf-8") as file:
            json.dump([], file)

    def test_create_hotel_success(self):
        result = Hotel.create_hotel("H1", "Hotel One", "NY", 10)
        self.assertTrue(result)

    def test_create_duplicate_hotel(self):
        Hotel.create_hotel("H1", "Hotel One", "NY", 10)
        result = Hotel.create_hotel("H1", "Hotel One", "NY", 10)
        self.assertFalse(result)

    def test_delete_existing_hotel(self):
        Hotel.create_hotel("H1", "Hotel One", "NY", 10)
        result = Hotel.delete_hotel("H1")
        self.assertTrue(result)

    def test_delete_nonexistent_hotel(self):
        result = Hotel.delete_hotel("H99")
        self.assertFalse(result)

    def test_reserve_room_success(self):
        Hotel.create_hotel("H1", "Hotel One", "NY", 1)
        result = Hotel.reserve_room("H1")
        self.assertTrue(result)

    def test_reserve_room_no_availability(self):
        Hotel.create_hotel("H1", "Hotel One", "NY", 1)
        Hotel.reserve_room("H1")
        result = Hotel.reserve_room("H1")
        self.assertFalse(result)

    def test_cancel_reservation_success(self):
        Hotel.create_hotel("H1", "Hotel One", "NY", 1)
        Hotel.reserve_room("H1")
        result = Hotel.cancel_reservation("H1")
        self.assertTrue(result)

    def test_cancel_reservation_without_reservations(self):
        Hotel.create_hotel("H1", "Hotel One", "NY", 1)
        result = Hotel.cancel_reservation("H1")
        self.assertFalse(result)

    def test_display_existing_hotel(self):
        Hotel.create_hotel("H1", "Hotel One", "NY", 5)
        hotel = Hotel.display_hotel("H1")
        self.assertIsNotNone(hotel)

    def test_display_nonexistent_hotel(self):
        hotel = Hotel.display_hotel("H99")
        self.assertIsNone(hotel)

    def test_modify_hotel_success(self):
        Hotel.create_hotel("H1", "Hotel One", "NY", 5)
        result = Hotel.modify_hotel("H1", name="Updated Hotel")
        self.assertTrue(result)

    def test_modify_nonexistent_hotel(self):
        result = Hotel.modify_hotel("H99", name="Updated")
        self.assertFalse(result)

    def test_reserve_nonexistent_hotel(self):
        result = Hotel.reserve_room("H99")
        self.assertFalse(result)

    def test_cancel_nonexistent_hotel(self):
        result = Hotel.cancel_reservation("H99")
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()

"""
Unit tests for Reservation class.
"""

import unittest
import json
from src.hotel import Hotel
from src.customer import Customer
from src.reservation import Reservation


HOTEL_FILE = "data/hotels.json"
CUSTOMER_FILE = "data/customers.json"
RESERVATION_FILE = "data/reservations.json"


class TestReservation(unittest.TestCase):

    def setUp(self):
        with open(HOTEL_FILE, "w", encoding="utf-8") as file:
            json.dump([], file)

        with open(CUSTOMER_FILE, "w", encoding="utf-8") as file:
            json.dump([], file)

        with open(RESERVATION_FILE, "w", encoding="utf-8") as file:
            json.dump([], file)

    def test_create_reservation_success(self):
        Hotel.create_hotel("H1", "Hotel One", "NY", 2)
        Customer.create_customer("C1", "John", "john@test.com")
        result = Reservation.create_reservation("R1", "C1", "H1")
        self.assertTrue(result)

    def test_duplicate_reservation(self):
        Hotel.create_hotel("H1", "Hotel One", "NY", 2)
        Customer.create_customer("C1", "John", "john@test.com")
        Reservation.create_reservation("R1", "C1", "H1")
        result = Reservation.create_reservation("R1", "C1", "H1")
        self.assertFalse(result)

    def test_reservation_invalid_customer(self):
        Hotel.create_hotel("H1", "Hotel One", "NY", 2)
        result = Reservation.create_reservation("R1", "C99", "H1")
        self.assertFalse(result)

    def test_reservation_invalid_hotel(self):
        Customer.create_customer("C1", "John", "john@test.com")
        result = Reservation.create_reservation("R1", "C1", "H99")
        self.assertFalse(result)

    def test_cancel_reservation_success(self):
        Hotel.create_hotel("H1", "Hotel One", "NY", 2)
        Customer.create_customer("C1", "John", "john@test.com")
        Reservation.create_reservation("R1", "C1", "H1")
        result = Reservation.cancel_reservation("R1")
        self.assertTrue(result)

    def test_cancel_nonexistent_reservation(self):
        result = Reservation.cancel_reservation("R99")
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()

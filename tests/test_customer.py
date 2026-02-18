"""
Unit tests for Customer class.
"""

import unittest
import json
from src.customer import Customer


CUSTOMER_FILE = "data/customers.json"


class TestCustomer(unittest.TestCase):

    def setUp(self):
        with open(CUSTOMER_FILE, "w", encoding="utf-8") as file:
            json.dump([], file)

    def test_create_customer_success(self):
        result = Customer.create_customer("C1", "John", "john@test.com")
        self.assertTrue(result)

    def test_create_duplicate_customer(self):
        Customer.create_customer("C1", "John", "john@test.com")
        result = Customer.create_customer("C1", "John", "john@test.com")
        self.assertFalse(result)

    def test_delete_existing_customer(self):
        Customer.create_customer("C1", "John", "john@test.com")
        result = Customer.delete_customer("C1")
        self.assertTrue(result)

    def test_delete_nonexistent_customer(self):
        result = Customer.delete_customer("C99")
        self.assertFalse(result)

    def test_modify_customer(self):
        Customer.create_customer("C1", "John", "john@test.com")
        result = Customer.modify_customer("C1", name="Jane")
        self.assertTrue(result)

    def test_modify_nonexistent_customer(self):
        result = Customer.modify_customer("C99", name="Jane")
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()

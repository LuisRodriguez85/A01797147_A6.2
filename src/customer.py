"""
Customer module.
Provides Customer class and customer management operations.
"""

from .storage import load_data, save_data


CUSTOMER_FILE = "data/customers.json"


class Customer:
    """
    Represents a Customer entity with persistence behavior.
    """

    def __init__(self, customer_id, name, email):
        self.customer_id = customer_id
        self.name = name
        self.email = email

    def to_dict(self):
        """
        Convert Customer object to dictionary format.
        """
        return {
            "customer_id": self.customer_id,
            "name": self.name,
            "email": self.email,
        }

    @staticmethod
    def create_customer(customer_id, name, email):
        """
        Create a new customer if it does not exist.
        """
        customers = load_data(CUSTOMER_FILE)

        for customer in customers:
            if customer["customer_id"] == customer_id:
                print("Customer already exists.")
                return False

        new_customer = Customer(customer_id, name, email)
        customers.append(new_customer.to_dict())
        save_data(CUSTOMER_FILE, customers)
        return True

    @staticmethod
    def delete_customer(customer_id):
        """
        Delete a customer by ID.
        """
        customers = load_data(CUSTOMER_FILE)
        updated_customers = [
            customer for customer in customers
            if customer["customer_id"] != customer_id
        ]

        if len(customers) == len(updated_customers):
            print("Customer not found.")
            return False

        save_data(CUSTOMER_FILE, updated_customers)
        return True

    @staticmethod
    def display_customer(customer_id):
        """
        Display customer information.
        """
        customers = load_data(CUSTOMER_FILE)

        for customer in customers:
            if customer["customer_id"] == customer_id:
                return customer

        print("Customer not found.")
        return None

    @staticmethod
    def modify_customer(customer_id, name=None, email=None):
        """
        Modify customer information.
        """
        customers = load_data(CUSTOMER_FILE)
        modified = False

        for customer in customers:
            if customer["customer_id"] == customer_id:
                if name:
                    customer["name"] = name
                if email:
                    customer["email"] = email
                modified = True
                break

        if not modified:
            print("Customer not found.")
            return False

        save_data(CUSTOMER_FILE, customers)
        return True

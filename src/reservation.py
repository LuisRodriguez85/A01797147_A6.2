"""
Reservation module.
Provides Reservation class and reservation management operations.
"""

from .storage import load_data, save_data
from .hotel import Hotel


RESERVATION_FILE = "data/reservations.json"
HOTEL_FILE = "data/hotels.json"
CUSTOMER_FILE = "data/customers.json"


class Reservation:
    """
    Represents a Reservation entity with persistence behavior.
    """

    def __init__(self, reservation_id, customer_id, hotel_id):
        self.reservation_id = reservation_id
        self.customer_id = customer_id
        self.hotel_id = hotel_id

    def to_dict(self):
        """
        Convert Reservation object to dictionary format.
        """
        return {
            "reservation_id": self.reservation_id,
            "customer_id": self.customer_id,
            "hotel_id": self.hotel_id,
        }

    @staticmethod
    def create_reservation(reservation_id, customer_id, hotel_id):
        """
        Create a reservation if customer and hotel exist.
        """
        reservations = load_data(RESERVATION_FILE)
        hotels = load_data(HOTEL_FILE)
        customers = load_data(CUSTOMER_FILE)

        # Check duplicate reservation
        for reservation in reservations:
            if reservation["reservation_id"] == reservation_id:
                print("Reservation already exists.")
                return False

        # Validate customer exists
        if not any(
            customer["customer_id"] == customer_id
            for customer in customers
        ):
            print("Customer does not exist.")
            return False

        # Validate hotel exists
        if not any(
            hotel["hotel_id"] == hotel_id
            for hotel in hotels
        ):
            print("Hotel does not exist.")
            return False

        # Reserve room in hotel
        if not Hotel.reserve_room(hotel_id):
            return False

        new_reservation = Reservation(
            reservation_id, customer_id, hotel_id
        )
        reservations.append(new_reservation.to_dict())
        save_data(RESERVATION_FILE, reservations)

        return True

    @staticmethod
    def cancel_reservation(reservation_id):
        """
        Cancel a reservation by ID.
        """
        reservations = load_data(RESERVATION_FILE)
        updated_reservations = []

        reservation_found = None

        for reservation in reservations:
            if reservation["reservation_id"] == reservation_id:
                reservation_found = reservation
            else:
                updated_reservations.append(reservation)

        if not reservation_found:
            print("Reservation not found.")
            return False

        # Free room in hotel
        Hotel.cancel_reservation(reservation_found["hotel_id"])

        save_data(RESERVATION_FILE, updated_reservations)
        return True

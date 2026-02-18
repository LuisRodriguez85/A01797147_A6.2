"""
Hotel module.
Provides Hotel class and hotel management operations.
"""

from .storage import load_data, save_data


HOTEL_FILE = "data/hotels.json"


class Hotel:
    """
    Represents a Hotel entity with persistence behavior.
    """

    def __init__(self, hotel_id, name, location, rooms):
        self.hotel_id = hotel_id
        self.name = name
        self.location = location
        self.rooms = rooms
        self.available_rooms = rooms

    def to_dict(self):
        """
        Convert Hotel object to dictionary format.
        """
        return {
            "hotel_id": self.hotel_id,
            "name": self.name,
            "location": self.location,
            "rooms": self.rooms,
            "available_rooms": self.available_rooms,
        }

    @staticmethod
    def create_hotel(hotel_id, name, location, rooms):
        """
        Create a new hotel if it does not exist.
        """
        hotels = load_data(HOTEL_FILE)

        for hotel in hotels:
            if hotel["hotel_id"] == hotel_id:
                print("Hotel already exists.")
                return False

        new_hotel = Hotel(hotel_id, name, location, rooms)
        hotels.append(new_hotel.to_dict())
        save_data(HOTEL_FILE, hotels)
        return True

    @staticmethod
    def delete_hotel(hotel_id):
        """
        Delete a hotel by ID.
        """
        hotels = load_data(HOTEL_FILE)
        updated_hotels = [
            hotel for hotel in hotels if hotel["hotel_id"] != hotel_id
        ]

        if len(hotels) == len(updated_hotels):
            print("Hotel not found.")
            return False

        save_data(HOTEL_FILE, updated_hotels)
        return True

    @staticmethod
    def display_hotel(hotel_id):
        """
        Display hotel information.
        """
        hotels = load_data(HOTEL_FILE)

        for hotel in hotels:
            if hotel["hotel_id"] == hotel_id:
                return hotel

        print("Hotel not found.")
        return None

    @staticmethod
    def modify_hotel(hotel_id, name=None, location=None, rooms=None):
        """
        Modify hotel information.
        """
        hotels = load_data(HOTEL_FILE)
        modified = False

        for hotel in hotels:
            if hotel["hotel_id"] == hotel_id:
                if name:
                    hotel["name"] = name
                if location:
                    hotel["location"] = location
                if rooms:
                    difference = rooms - hotel["rooms"]
                    hotel["rooms"] = rooms
                    hotel["available_rooms"] += difference
                modified = True
                break

        if not modified:
            print("Hotel not found.")
            return False

        save_data(HOTEL_FILE, hotels)
        return True

    @staticmethod
    def reserve_room(hotel_id):
        """
        Reserve one room if available.
        """
        hotels = load_data(HOTEL_FILE)

        for hotel in hotels:
            if hotel["hotel_id"] == hotel_id:
                if hotel["available_rooms"] <= 0:
                    print("No rooms available.")
                    return False
                hotel["available_rooms"] -= 1
                save_data(HOTEL_FILE, hotels)
                return True

        print("Hotel not found.")
        return False

    @staticmethod
    def cancel_reservation(hotel_id):
        """
        Cancel a reservation and free one room.
        """
        hotels = load_data(HOTEL_FILE)

        for hotel in hotels:
            if hotel["hotel_id"] == hotel_id:
                if hotel["available_rooms"] >= hotel["rooms"]:
                    print("No reservations to cancel.")
                    return False
                hotel["available_rooms"] += 1
                save_data(HOTEL_FILE, hotels)
                return True

        print("Hotel not found.")
        return False

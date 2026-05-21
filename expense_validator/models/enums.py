from enum import Enum


class ExpenseType(str, Enum):
    AIRFARE = "airfare"
    ENTERTAINMENT = "entertainment"
    CLIENT_HOSTING = "client_hosting"
    MEALS = "meals"
    TRAVEL = "travel"
    OTHER = "other"


class VendorType(str, Enum):
    RESTAURANT = "restaurant"
    AIRLINE = "airline"
    HOTEL = "hotel"
    THEATER = "theater"
    OTHER = "other"

from enum import Enum

class ListingHotelType0Source(str, Enum):
    AIRBNB = "airbnb"
    BOOKING = "booking"
    PMS = "pms"

    def __str__(self) -> str:
        return str(self.value)

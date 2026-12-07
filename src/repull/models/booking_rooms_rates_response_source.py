from enum import Enum

class BookingRoomsRatesResponseSource(str, Enum):
    BOOKING = "booking"
    EXTRANET = "extranet"
    MIRROR = "mirror"

    def __str__(self) -> str:
        return str(self.value)

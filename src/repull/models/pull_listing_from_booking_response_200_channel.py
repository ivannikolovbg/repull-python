from enum import Enum

class PullListingFromBookingResponse200Channel(str, Enum):
    BOOKING = "booking"

    def __str__(self) -> str:
        return str(self.value)

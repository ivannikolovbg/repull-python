from enum import Enum

class ListingPublishBookingAcceptedChannel(str, Enum):
    BOOKING = "booking"

    def __str__(self) -> str:
        return str(self.value)

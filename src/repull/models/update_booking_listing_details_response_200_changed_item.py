from enum import Enum

class UpdateBookingListingDetailsResponse200ChangedItem(str, Enum):
    FLOORS = "floors"
    INTERIORSIZE = "interiorSize"

    def __str__(self) -> str:
        return str(self.value)

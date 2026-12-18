from enum import Enum

class ListingContentUpdateRequestOccupancyBathroomDetailsType0ItemType(str, Enum):
    PRIVATE = "private"
    SHARED = "shared"

    def __str__(self) -> str:
        return str(self.value)

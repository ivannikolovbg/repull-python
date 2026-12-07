from enum import Enum

class BookingContentFacilityState(str, Enum):
    MISSING = "MISSING"
    PRESENT = "PRESENT"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class BookingHostProfileHostLocation(str, Enum):
    OFFSITE = "offsite"
    ONSITE = "onsite"

    def __str__(self) -> str:
        return str(self.value)

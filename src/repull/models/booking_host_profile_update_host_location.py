from enum import Enum

class BookingHostProfileUpdateHostLocation(str, Enum):
    OFFSITE = "offsite"
    ONSITE = "onsite"

    def __str__(self) -> str:
        return str(self.value)

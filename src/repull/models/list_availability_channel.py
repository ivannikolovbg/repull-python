from enum import Enum

class ListAvailabilityChannel(str, Enum):
    BOOKING = "booking"
    VRBO = "vrbo"

    def __str__(self) -> str:
        return str(self.value)

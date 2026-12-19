from enum import Enum

class GetAvailabilityChannel(str, Enum):
    BOOKING = "booking"
    VRBO = "vrbo"

    def __str__(self) -> str:
        return str(self.value)

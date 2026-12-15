from enum import Enum

class RatePlanChannel(str, Enum):
    BOOKING = "booking"
    EXPEDIA = "expedia"

    def __str__(self) -> str:
        return str(self.value)

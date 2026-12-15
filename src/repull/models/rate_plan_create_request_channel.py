from enum import Enum

class RatePlanCreateRequestChannel(str, Enum):
    BOOKING = "booking"
    EXPEDIA = "expedia"

    def __str__(self) -> str:
        return str(self.value)

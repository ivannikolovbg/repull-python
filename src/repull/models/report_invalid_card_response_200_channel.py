from enum import Enum

class ReportInvalidCardResponse200Channel(str, Enum):
    BOOKING = "booking"
    EXPEDIA = "expedia"

    def __str__(self) -> str:
        return str(self.value)

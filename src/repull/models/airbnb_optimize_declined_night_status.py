from enum import Enum

class AirbnbOptimizeDeclinedNightStatus(str, Enum):
    ALREADY_BOOKED = "ALREADY_BOOKED"
    NOT_ALLOWED = "NOT_ALLOWED"
    NOT_AVAILABLE = "NOT_AVAILABLE"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class KeptClosedNightReason(str, Enum):
    RESERVATION_HOLDS_NIGHT = "reservation_holds_night"

    def __str__(self) -> str:
        return str(self.value)

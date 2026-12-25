from enum import Enum

class ReservationAirbnbSeamlessEntryStatus(str, Enum):
    ENDED = "ended"
    FAILED = "failed"
    PENDING = "pending"
    SENT = "sent"

    def __str__(self) -> str:
        return str(self.value)

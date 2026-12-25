from enum import Enum

class AirbnbOptimizeHoldChannelState(str, Enum):
    CLOSED = "closed"
    FAILED = "failed"
    PENDING = "pending"
    REOPENED = "reopened"
    SCHEDULED = "scheduled"

    def __str__(self) -> str:
        return str(self.value)

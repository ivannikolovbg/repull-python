from enum import Enum

class AirbnbOptimizeWindowStartedPayloadChannelsItemState(str, Enum):
    CLOSED = "closed"
    FAILED = "failed"

    def __str__(self) -> str:
        return str(self.value)

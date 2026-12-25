from enum import Enum

class AirbnbSeamlessEntryDisconnectedPayloadStatus(str, Enum):
    DISCONNECTED = "disconnected"

    def __str__(self) -> str:
        return str(self.value)

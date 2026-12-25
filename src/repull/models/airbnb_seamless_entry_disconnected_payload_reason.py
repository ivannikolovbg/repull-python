from enum import Enum

class AirbnbSeamlessEntryDisconnectedPayloadReason(str, Enum):
    REMOVED_ON_AIRBNB = "removed_on_airbnb"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class AirbnbSeamlessEntryDisconnectedEventEvent(str, Enum):
    AIRBNB_SEAMLESS_ENTRY_DISCONNECTED = "airbnb.seamless_entry.disconnected"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class AirbnbSeamlessEntryStatus(str, Enum):
    DISABLED = "disabled"
    DISCONNECTED = "disconnected"
    ERROR = "error"
    NOT_ENABLED = "not_enabled"
    SYNCED = "synced"

    def __str__(self) -> str:
        return str(self.value)

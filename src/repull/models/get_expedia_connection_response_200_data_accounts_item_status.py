from enum import Enum

class GetExpediaConnectionResponse200DataAccountsItemStatus(str, Enum):
    CONNECTED = "connected"
    RECONNECT_REQUIRED = "reconnect_required"

    def __str__(self) -> str:
        return str(self.value)

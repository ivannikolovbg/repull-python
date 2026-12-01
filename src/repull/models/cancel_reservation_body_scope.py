from enum import Enum

class CancelReservationBodyScope(str, Enum):
    REPULL = "repull"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class ConfirmReservationResponse200ConfirmedIn(str, Enum):
    REPULL = "repull"

    def __str__(self) -> str:
        return str(self.value)

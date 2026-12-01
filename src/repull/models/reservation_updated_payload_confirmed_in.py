from enum import Enum

class ReservationUpdatedPayloadConfirmedIn(str, Enum):
    REPULL = "repull"

    def __str__(self) -> str:
        return str(self.value)

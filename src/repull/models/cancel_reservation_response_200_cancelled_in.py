from enum import Enum

class CancelReservationResponse200CancelledIn(str, Enum):
    REPULL = "repull"

    def __str__(self) -> str:
        return str(self.value)

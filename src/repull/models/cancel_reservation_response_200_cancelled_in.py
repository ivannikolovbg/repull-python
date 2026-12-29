from enum import Enum

class CancelReservationResponse200CancelledIn(str, Enum):
    AIRBNB = "airbnb"
    REPULL = "repull"

    def __str__(self) -> str:
        return str(self.value)

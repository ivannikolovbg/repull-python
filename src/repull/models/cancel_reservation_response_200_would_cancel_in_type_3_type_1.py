from enum import Enum

class CancelReservationResponse200WouldCancelInType3Type1(str, Enum):
    AIRBNB = "airbnb"
    PMS = "pms"
    REPULL = "repull"

    def __str__(self) -> str:
        return str(self.value)

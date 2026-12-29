from enum import Enum

class AcceptAirbnbAlterationResponse200Status(str, Enum):
    ACCEPTED = "accepted"
    CANCELED = "canceled"
    DECLINED = "declined"

    def __str__(self) -> str:
        return str(self.value)

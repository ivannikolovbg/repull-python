from enum import Enum

class DeclineAirbnbAlterationResponse200Status(str, Enum):
    ACCEPTED = "accepted"
    CANCELED = "canceled"
    DECLINED = "declined"

    def __str__(self) -> str:
        return str(self.value)

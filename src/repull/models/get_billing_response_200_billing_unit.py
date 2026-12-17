from enum import Enum

class GetBillingResponse200BillingUnit(str, Enum):
    LISTING = "listing"
    ROOM = "room"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class GetUsageTierResponse200BillableType0Unit(str, Enum):
    LISTING = "listing"
    ROOM = "room"

    def __str__(self) -> str:
        return str(self.value)

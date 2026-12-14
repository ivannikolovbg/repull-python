from enum import Enum

class ListingActiveResponseKind(str, Enum):
    ROOM_TYPE = "room_type"

    def __str__(self) -> str:
        return str(self.value)

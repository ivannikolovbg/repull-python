from enum import Enum

class RatePlanScope(str, Enum):
    PROPERTY = "property"
    ROOM_TYPE = "room_type"

    def __str__(self) -> str:
        return str(self.value)

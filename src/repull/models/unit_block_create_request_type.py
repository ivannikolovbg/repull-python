from enum import Enum

class UnitBlockCreateRequestType(str, Enum):
    BLOCKED = "blocked"
    HOLD = "hold"
    OUT_OF_SERVICE = "out_of_service"

    def __str__(self) -> str:
        return str(self.value)

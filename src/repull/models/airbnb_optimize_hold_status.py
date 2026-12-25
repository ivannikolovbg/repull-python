from enum import Enum

class AirbnbOptimizeHoldStatus(str, Enum):
    ACTIVE = "active"
    RELEASED = "released"

    def __str__(self) -> str:
        return str(self.value)

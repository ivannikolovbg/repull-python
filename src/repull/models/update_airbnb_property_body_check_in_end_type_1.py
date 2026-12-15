from enum import Enum

class UpdateAirbnbPropertyBodyCheckInEndType1(str, Enum):
    FLEXIBLE = "FLEXIBLE"

    def __str__(self) -> str:
        return str(self.value)

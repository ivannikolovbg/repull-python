from enum import Enum

class GetAirbnbPropertyResponse200AttributesCheckInEndType1(str, Enum):
    FLEXIBLE = "FLEXIBLE"

    def __str__(self) -> str:
        return str(self.value)

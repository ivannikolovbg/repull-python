from enum import Enum

class UpdateAirbnbHouseRulesResponse200Type0ReadBack(str, Enum):
    UNAVAILABLE = "unavailable"

    def __str__(self) -> str:
        return str(self.value)

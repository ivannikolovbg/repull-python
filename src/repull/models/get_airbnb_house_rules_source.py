from enum import Enum

class GetAirbnbHouseRulesSource(str, Enum):
    LIVE = "live"
    STORED = "stored"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class ListAirbnbOptimizeOpportunitiesState(str, Enum):
    EXPIRED = "expired"
    OPEN = "open"
    OPTED_IN = "opted_in"
    OPTED_OUT = "opted_out"

    def __str__(self) -> str:
        return str(self.value)

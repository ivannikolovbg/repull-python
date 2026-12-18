from enum import Enum

class RatePlanUpdateRequestPricingType(str, Enum):
    LOS = "los"
    OBP = "obp"
    RLO = "rlo"
    STANDARD = "standard"

    def __str__(self) -> str:
        return str(self.value)

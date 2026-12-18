from enum import Enum

class RatePlanPricingTypeChangeFromType1(str, Enum):
    LOS = "los"
    MIXED = "mixed"
    OBP = "obp"
    RLO = "rlo"
    STANDARD = "standard"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class RatePlanPricingTypeChangeFromType3Type1(str, Enum):
    LOS = "los"
    MIXED = "mixed"
    OBP = "obp"
    RLO = "rlo"
    STANDARD = "standard"

    def __str__(self) -> str:
        return str(self.value)

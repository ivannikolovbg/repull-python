from enum import Enum

class RatePlanPricingTypeType1(str, Enum):
    LOS = "los"
    MIXED = "mixed"
    OBP = "obp"
    RLO = "rlo"
    STANDARD = "standard"

    def __str__(self) -> str:
        return str(self.value)

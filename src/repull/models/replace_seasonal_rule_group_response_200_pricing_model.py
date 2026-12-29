from enum import Enum

class ReplaceSeasonalRuleGroupResponse200PricingModel(str, Enum):
    LOS = "los"
    STANDARD = "standard"

    def __str__(self) -> str:
        return str(self.value)

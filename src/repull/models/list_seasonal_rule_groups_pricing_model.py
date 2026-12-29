from enum import Enum

class ListSeasonalRuleGroupsPricingModel(str, Enum):
    LOS = "los"
    STANDARD = "standard"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class UpdateListingPricingResponse200Type(str, Enum):
    SEASONAL_RULES = "seasonal_rules"

    def __str__(self) -> str:
        return str(self.value)

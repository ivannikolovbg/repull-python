from enum import Enum

class UpdateListingPricingBodyType(str, Enum):
    SEASONAL_RULES = "seasonal_rules"

    def __str__(self) -> str:
        return str(self.value)

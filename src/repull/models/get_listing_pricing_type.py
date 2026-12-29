from enum import Enum

class GetListingPricingType(str, Enum):
    RECOMMENDATIONS = "recommendations"
    SEASONAL_RULES = "seasonal_rules"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class GetListingPricingResponse200Type1PricingModel(str, Enum):
    LOS = "los"
    STANDARD = "standard"

    def __str__(self) -> str:
        return str(self.value)

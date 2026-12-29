from enum import Enum

class GetAirbnbListingPricingResponse200DataFeesItemAmountType(str, Enum):
    FLAT = "flat"
    PERCENT = "percent"

    def __str__(self) -> str:
        return str(self.value)

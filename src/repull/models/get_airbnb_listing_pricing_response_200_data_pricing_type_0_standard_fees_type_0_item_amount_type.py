from enum import Enum

class GetAirbnbListingPricingResponse200DataPricingType0StandardFeesType0ItemAmountType(str, Enum):
    FLAT = "flat"
    PERCENT = "percent"

    def __str__(self) -> str:
        return str(self.value)

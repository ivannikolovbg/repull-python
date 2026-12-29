from enum import Enum

class GetAirbnbListingPricingResponse200DataTaxesItemSource(str, Enum):
    AIRBNB_COLLECTED = "airbnb_collected"
    PASS_THROUGH = "pass_through"

    def __str__(self) -> str:
        return str(self.value)

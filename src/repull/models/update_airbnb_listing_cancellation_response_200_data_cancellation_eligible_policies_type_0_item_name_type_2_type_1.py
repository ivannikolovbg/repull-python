from enum import Enum

class UpdateAirbnbListingCancellationResponse200DataCancellationEligiblePoliciesType0ItemNameType2Type1(str, Enum):
    FIRM = "firm"
    FLEXIBLE = "flexible"
    LIMITED = "limited"
    MODERATE = "moderate"
    STRICT = "strict"
    SUPER_STRICT = "super_strict"

    def __str__(self) -> str:
        return str(self.value)

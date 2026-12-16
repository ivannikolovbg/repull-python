from enum import Enum

class UpdateAirbnbHouseRulesResponse200Type0DataLocalRulesType0TypesItem(str, Enum):
    HOMEOWNERS_ASSOCIATION = "HOMEOWNERS_ASSOCIATION"
    LOCAL_GOVERNMENT = "LOCAL_GOVERNMENT"

    def __str__(self) -> str:
        return str(self.value)

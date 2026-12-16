from enum import Enum

class GetAirbnbHouseRulesResponse200DataLocalRulesType0TypesItem(str, Enum):
    HOMEOWNERS_ASSOCIATION = "HOMEOWNERS_ASSOCIATION"
    LOCAL_GOVERNMENT = "LOCAL_GOVERNMENT"

    def __str__(self) -> str:
        return str(self.value)

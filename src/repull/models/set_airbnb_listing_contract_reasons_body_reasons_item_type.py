from enum import Enum

class SetAirbnbListingContractReasonsBodyReasonsItemType(str, Enum):
    LUXE = "luxe"
    MONTHLY_STAYS = "monthly_stays"
    OPTIONAL_AMENITIES = "optional_amenities"
    OTHER = "other"
    REQUIRED_BY_LAW_OR_HOA = "required_by_law_or_hoa"

    def __str__(self) -> str:
        return str(self.value)

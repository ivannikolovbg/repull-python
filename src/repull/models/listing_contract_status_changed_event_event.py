from enum import Enum

class ListingContractStatusChangedEventEvent(str, Enum):
    LISTING_CONTRACT_STATUS_CHANGED = "listing.contract.status_changed"

    def __str__(self) -> str:
        return str(self.value)

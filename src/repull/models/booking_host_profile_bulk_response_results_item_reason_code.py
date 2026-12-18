from enum import Enum

class BookingHostProfileBulkResponseResultsItemReasonCode(str, Enum):
    LISTING_INACTIVE = "listing_inactive"
    NOT_AVAILABLE_ON_EXTRANET = "not_available_on_extranet"
    NOT_FOUND = "not_found"

    def __str__(self) -> str:
        return str(self.value)

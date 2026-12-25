from enum import Enum

class GetBookingListingQualityResponse200DataUnavailableItemPart(str, Enum):
    OPPORTUNITIES = "opportunities"
    SCORES = "scores"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class GetListingQualityResponse200ChannelsBookingDataUnavailableItemPart(str, Enum):
    OPPORTUNITIES = "opportunities"
    SCORES = "scores"

    def __str__(self) -> str:
        return str(self.value)

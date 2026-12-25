from enum import Enum

class GetListingQualityResponse200ChannelsBookingDataNextStepsItemSource(str, Enum):
    CONTENT_SCORE = "content_score"
    OPPORTUNITY = "opportunity"

    def __str__(self) -> str:
        return str(self.value)

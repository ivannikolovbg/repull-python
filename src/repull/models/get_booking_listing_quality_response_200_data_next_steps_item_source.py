from enum import Enum

class GetBookingListingQualityResponse200DataNextStepsItemSource(str, Enum):
    CONTENT_SCORE = "content_score"
    OPPORTUNITY = "opportunity"

    def __str__(self) -> str:
        return str(self.value)

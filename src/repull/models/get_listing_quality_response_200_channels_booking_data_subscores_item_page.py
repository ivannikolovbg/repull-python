from enum import Enum

class GetListingQualityResponse200ChannelsBookingDataSubscoresItemPage(str, Enum):
    CONTENT_SCORE = "content_score"
    QUALITY_RATING = "quality_rating"
    REVIEW_SCORE = "review_score"
    WORK_FRIENDLY_SCORE = "work_friendly_score"

    def __str__(self) -> str:
        return str(self.value)

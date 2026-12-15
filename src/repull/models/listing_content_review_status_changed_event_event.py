from enum import Enum

class ListingContentReviewStatusChangedEventEvent(str, Enum):
    LISTING_CONTENT_REVIEW_STATUS_CHANGED = "listing.content_review.status_changed"

    def __str__(self) -> str:
        return str(self.value)

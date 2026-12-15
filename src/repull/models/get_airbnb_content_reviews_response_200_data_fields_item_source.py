from enum import Enum

class GetAirbnbContentReviewsResponse200DataFieldsItemSource(str, Enum):
    AIRBNB_WEBHOOK = "airbnb_webhook"
    LIVE_READ = "live_read"
    SYNC = "sync"

    def __str__(self) -> str:
        return str(self.value)

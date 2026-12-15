from enum import Enum

class GetAirbnbContentReviewsResponse200DataReadFrom(str, Enum):
    LIVE = "live"
    STORED = "stored"

    def __str__(self) -> str:
        return str(self.value)

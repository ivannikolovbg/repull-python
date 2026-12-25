from enum import Enum

class GetAirbnbListingQualityResponse200HostType0Source(str, Enum):
    AIRBNB = "airbnb"
    LISTINGS_AGGREGATE = "listings_aggregate"

    def __str__(self) -> str:
        return str(self.value)

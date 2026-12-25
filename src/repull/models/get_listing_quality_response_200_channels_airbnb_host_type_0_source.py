from enum import Enum

class GetListingQualityResponse200ChannelsAirbnbHostType0Source(str, Enum):
    AIRBNB = "airbnb"
    LISTINGS_AGGREGATE = "listings_aggregate"

    def __str__(self) -> str:
        return str(self.value)

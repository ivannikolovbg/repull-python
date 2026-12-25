from enum import Enum

class GetListingQualityResponse200ChannelsExpediaStatus(str, Enum):
    OK = "ok"
    PENDING = "pending"
    UNAVAILABLE = "unavailable"

    def __str__(self) -> str:
        return str(self.value)

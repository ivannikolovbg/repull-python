from enum import Enum

class RatePlanAvailabilityBatchWriteRequestItemsItemChannelsItem(str, Enum):
    BOOKING = "booking"

    def __str__(self) -> str:
        return str(self.value)

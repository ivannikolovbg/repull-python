from enum import Enum

class ChannelScopedAvailabilityWriteChannelsItem(str, Enum):
    AIRBNB = "airbnb"
    BOOKING = "booking"
    EXPEDIA = "expedia"
    TIKET = "tiket"
    VRBO = "vrbo"

    def __str__(self) -> str:
        return str(self.value)

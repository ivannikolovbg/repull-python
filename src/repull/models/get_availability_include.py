from enum import Enum

class GetAvailabilityInclude(str, Enum):
    CHANNEL_DATA = "channel_data"

    def __str__(self) -> str:
        return str(self.value)

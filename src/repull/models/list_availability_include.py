from enum import Enum

class ListAvailabilityInclude(str, Enum):
    CHANNEL_DATA = "channel_data"

    def __str__(self) -> str:
        return str(self.value)

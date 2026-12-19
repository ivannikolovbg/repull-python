from enum import Enum

class VrboChannelAvailabilitySource(str, Enum):
    CHANNEL = "channel"

    def __str__(self) -> str:
        return str(self.value)

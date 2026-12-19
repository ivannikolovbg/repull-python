from enum import Enum

class ListAvailabilitySource(str, Enum):
    CHANNEL = "channel"
    STORED = "stored"

    def __str__(self) -> str:
        return str(self.value)

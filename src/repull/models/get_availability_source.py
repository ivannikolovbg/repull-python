from enum import Enum

class GetAvailabilitySource(str, Enum):
    CHANNEL = "channel"
    STORED = "stored"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class ChannelClosureReason(str, Enum):
    AIRBNB_EXCLUSIVE = "airbnb_exclusive"

    def __str__(self) -> str:
        return str(self.value)

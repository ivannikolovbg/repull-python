from enum import Enum

class AccountCalendarAccessChangedPayloadProvider(str, Enum):
    EXPEDIA = "expedia"
    VRBO = "vrbo"

    def __str__(self) -> str:
        return str(self.value)

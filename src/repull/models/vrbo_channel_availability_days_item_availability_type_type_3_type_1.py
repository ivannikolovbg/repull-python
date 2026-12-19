from enum import Enum

class VrboChannelAvailabilityDaysItemAvailabilityTypeType3Type1(str, Enum):
    AVAILABLE = "available"
    BLOCKED = "blocked"
    BOOKED = "booked"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class VrboChannelAvailabilityDaysItemAvailabilityTypeType1(str, Enum):
    AVAILABLE = "available"
    BLOCKED = "blocked"
    BOOKED = "booked"

    def __str__(self) -> str:
        return str(self.value)

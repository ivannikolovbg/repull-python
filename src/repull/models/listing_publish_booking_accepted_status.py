from enum import Enum

class ListingPublishBookingAcceptedStatus(str, Enum):
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)

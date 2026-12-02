from enum import Enum

class UpdateExpediaListingBookingSettingsResponse202Status(str, Enum):
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)

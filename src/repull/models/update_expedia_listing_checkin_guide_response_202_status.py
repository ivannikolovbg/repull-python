from enum import Enum

class UpdateExpediaListingCheckinGuideResponse202Status(str, Enum):
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)

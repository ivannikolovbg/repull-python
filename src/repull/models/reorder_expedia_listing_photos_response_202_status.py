from enum import Enum

class ReorderExpediaListingPhotosResponse202Status(str, Enum):
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)

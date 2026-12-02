from enum import Enum

class DeleteExpediaListingPhotosResponse202Status(str, Enum):
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)

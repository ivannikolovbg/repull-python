from enum import Enum

class AddExpediaListingPhotosResponse202Status(str, Enum):
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)

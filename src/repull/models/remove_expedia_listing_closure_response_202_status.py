from enum import Enum

class RemoveExpediaListingClosureResponse202Status(str, Enum):
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class GetExpediaListingAmenitiesResponse202Status(str, Enum):
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)

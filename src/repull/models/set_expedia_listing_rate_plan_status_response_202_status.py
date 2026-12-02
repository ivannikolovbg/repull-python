from enum import Enum

class SetExpediaListingRatePlanStatusResponse202Status(str, Enum):
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)

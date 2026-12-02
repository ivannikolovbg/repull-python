from enum import Enum

class GetExpediaListingHouseRulesResponse202Status(str, Enum):
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)

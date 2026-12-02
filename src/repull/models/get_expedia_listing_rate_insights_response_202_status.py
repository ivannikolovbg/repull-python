from enum import Enum

class GetExpediaListingRateInsightsResponse202Status(str, Enum):
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)

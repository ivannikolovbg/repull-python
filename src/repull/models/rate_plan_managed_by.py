from enum import Enum

class RatePlanManagedBy(str, Enum):
    API = "api"
    CHANNEL = "channel"

    def __str__(self) -> str:
        return str(self.value)

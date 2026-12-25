from enum import Enum

class AirbnbOptimizeFeatureState(str, Enum):
    ENABLED = "enabled"
    NOT_ENABLED = "not_enabled"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)

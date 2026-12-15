from enum import Enum

class RatePlanType(str, Enum):
    DERIVED = "derived"
    STANDALONE = "standalone"

    def __str__(self) -> str:
        return str(self.value)

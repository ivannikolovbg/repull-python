from enum import Enum

class RatePlanListResponseLinkErrorsItemChannel(str, Enum):
    EXPEDIA = "expedia"

    def __str__(self) -> str:
        return str(self.value)

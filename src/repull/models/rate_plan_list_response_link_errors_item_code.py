from enum import Enum

class RatePlanListResponseLinkErrorsItemCode(str, Enum):
    DERIVED_NOT_AVAILABLE = "derived_not_available"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class RatePlanCreateRequestDerivedKind(str, Enum):
    NON_REFUNDABLE = "non_refundable"
    PACKAGE = "package"

    def __str__(self) -> str:
        return str(self.value)

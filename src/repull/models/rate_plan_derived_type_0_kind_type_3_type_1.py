from enum import Enum

class RatePlanDerivedType0KindType3Type1(str, Enum):
    NON_REFUNDABLE = "non_refundable"
    PACKAGE = "package"

    def __str__(self) -> str:
        return str(self.value)

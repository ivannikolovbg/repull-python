from enum import Enum

class RatePlanCancellationPolicyType0CodeType2Type1(str, Enum):
    FLEXIBLE = "flexible"
    FREE_CANCELLATION = "free_cancellation"
    MODERATE = "moderate"
    NON_REFUNDABLE = "non_refundable"
    STRICT = "strict"
    SUPER_STRICT_30 = "super_strict_30"
    SUPER_STRICT_60 = "super_strict_60"

    def __str__(self) -> str:
        return str(self.value)

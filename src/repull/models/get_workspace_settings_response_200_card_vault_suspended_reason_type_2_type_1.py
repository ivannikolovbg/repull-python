from enum import Enum

class GetWorkspaceSettingsResponse200CardVaultSuspendedReasonType2Type1(str, Enum):
    PAYMENT_FAILED = "payment_failed"
    SUBSCRIPTION_CANCELLED = "subscription_cancelled"

    def __str__(self) -> str:
        return str(self.value)

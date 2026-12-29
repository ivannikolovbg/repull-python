from enum import Enum

class UpdateAirbnbBookingSettingsResponse200DataSettingsCancellationEligiblePoliciesType0ItemStayType2Type1(str, Enum):
    LONG = "long"
    NON_REFUNDABLE = "non_refundable"
    SHORT = "short"

    def __str__(self) -> str:
        return str(self.value)

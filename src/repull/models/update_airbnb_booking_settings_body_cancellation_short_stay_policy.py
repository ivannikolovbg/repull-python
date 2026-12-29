from enum import Enum

class UpdateAirbnbBookingSettingsBodyCancellationShortStayPolicy(str, Enum):
    CANCEL_BETTER_STRICT_WITH_GRACE_PERIOD = "CANCEL_BETTER_STRICT_WITH_GRACE_PERIOD"
    CANCEL_FIRM_14 = "CANCEL_FIRM_14"
    CANCEL_FLEXIBLE = "CANCEL_FLEXIBLE"
    CANCEL_MODERATE = "CANCEL_MODERATE"
    CANCEL_STRICT_14_WITH_GRACE_PERIOD = "CANCEL_STRICT_14_WITH_GRACE_PERIOD"
    CANCEL_SUPER_STRICT_30 = "CANCEL_SUPER_STRICT_30"
    CANCEL_SUPER_STRICT_60 = "CANCEL_SUPER_STRICT_60"
    FIRM = "firm"
    FLEXIBLE = "flexible"
    LIMITED = "limited"
    MODERATE = "moderate"
    STRICT = "strict"
    SUPER_STRICT = "super_strict"

    def __str__(self) -> str:
        return str(self.value)

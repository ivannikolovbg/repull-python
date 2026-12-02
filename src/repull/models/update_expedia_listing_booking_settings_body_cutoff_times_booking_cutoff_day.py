from enum import Enum

class UpdateExpediaListingBookingSettingsBodyCutoffTimesBookingCutoffDay(str, Enum):
    NEXTDAY = "NextDay"
    SAMEDAY = "SameDay"

    def __str__(self) -> str:
        return str(self.value)

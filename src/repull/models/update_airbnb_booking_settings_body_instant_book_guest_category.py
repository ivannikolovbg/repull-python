from enum import Enum

class UpdateAirbnbBookingSettingsBodyInstantBookGuestCategory(str, Enum):
    EVERYONE = "everyone"
    EXPERIENCED_GUESTS_ONLY = "experienced_guests_only"
    OFF = "off"
    RECOMMENDED_GUESTS_ONLY = "recommended_guests_only"
    WELL_REVIEWED_GUESTS = "well_reviewed_guests"

    def __str__(self) -> str:
        return str(self.value)

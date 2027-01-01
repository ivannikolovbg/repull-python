from enum import Enum

class GetAirbnbBookingSettingsResponse200DataInstantBookGuestCategory(str, Enum):
    EVERYONE = "everyone"
    OFF = "off"
    WELL_REVIEWED_GUESTS = "well_reviewed_guests"

    def __str__(self) -> str:
        return str(self.value)

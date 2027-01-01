from enum import Enum

class UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType2Type1(str, Enum):
    EVERYONE = "everyone"
    OFF = "off"
    WELL_REVIEWED_GUESTS = "well_reviewed_guests"

    def __str__(self) -> str:
        return str(self.value)

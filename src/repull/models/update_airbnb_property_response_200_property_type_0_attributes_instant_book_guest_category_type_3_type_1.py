from enum import Enum

class UpdateAirbnbPropertyResponse200PropertyType0AttributesInstantBookGuestCategoryType3Type1(str, Enum):
    EVERYONE = "everyone"
    EXPERIENCED_GUESTS_ONLY = "experienced_guests_only"
    OFF = "off"
    RECOMMENDED_GUESTS_ONLY = "recommended_guests_only"

    def __str__(self) -> str:
        return str(self.value)

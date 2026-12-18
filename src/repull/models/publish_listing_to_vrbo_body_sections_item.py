from enum import Enum

class PublishListingToVrboBodySectionsItem(str, Enum):
    ADDITIONAL_INFO = "additional-info"
    AMENITIES = "amenities"
    BOOKING_SETTINGS = "booking-settings"
    CANCELLATION = "cancellation"
    CHECKIN_GUIDE = "checkin-guide"
    DESCRIPTIONS = "descriptions"
    DETAILS = "details"
    FEES = "fees"
    HOUSE_RULES = "house-rules"
    LOCATION = "location"
    PRICING = "pricing"
    PROTECTION = "protection"
    RATES = "rates"
    ROOMS = "rooms"
    STORY = "story"

    def __str__(self) -> str:
        return str(self.value)

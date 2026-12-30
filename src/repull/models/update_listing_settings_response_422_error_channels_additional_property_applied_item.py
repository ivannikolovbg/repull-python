from enum import Enum

class UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyAppliedItem(str, Enum):
    ADVANCENOTICE = "advanceNotice"
    BOOKINGWINDOW = "bookingWindow"
    CHECKIN = "checkIn"
    CHECKOUT = "checkOut"
    INSTANTBOOK = "instantBook"
    PREPARATIONTIME = "preparationTime"
    SAMEDAYCUTOFF = "sameDayCutoff"

    def __str__(self) -> str:
        return str(self.value)

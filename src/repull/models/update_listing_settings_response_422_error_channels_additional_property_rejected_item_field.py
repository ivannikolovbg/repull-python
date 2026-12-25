from enum import Enum

class UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyRejectedItemField(str, Enum):
    ADVANCENOTICE = "advanceNotice"
    BOOKINGWINDOW = "bookingWindow"
    CHECKIN = "checkIn"
    CHECKOUT = "checkOut"
    INSTANTBOOK = "instantBook"
    PREPARATIONTIME = "preparationTime"

    def __str__(self) -> str:
        return str(self.value)

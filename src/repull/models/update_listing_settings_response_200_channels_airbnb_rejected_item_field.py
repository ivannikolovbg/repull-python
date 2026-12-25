from enum import Enum

class UpdateListingSettingsResponse200ChannelsAirbnbRejectedItemField(str, Enum):
    ADVANCENOTICE = "advanceNotice"
    BOOKINGWINDOW = "bookingWindow"
    CHECKIN = "checkIn"
    CHECKOUT = "checkOut"
    INSTANTBOOK = "instantBook"
    PREPARATIONTIME = "preparationTime"

    def __str__(self) -> str:
        return str(self.value)

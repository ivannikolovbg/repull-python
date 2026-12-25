from enum import Enum

class UpdateListingSettingsResponse200SettingsType0ConnectedChannelsItem(str, Enum):
    AIRBNB = "airbnb"
    BOOKING = "booking"
    EXPEDIA = "expedia"
    VRBO = "vrbo"

    def __str__(self) -> str:
        return str(self.value)

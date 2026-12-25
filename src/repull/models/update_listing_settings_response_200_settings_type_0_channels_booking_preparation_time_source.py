from enum import Enum

class UpdateListingSettingsResponse200SettingsType0ChannelsBookingPreparationTimeSource(str, Enum):
    CHANNEL = "channel"
    CHANNEL_DEFAULT = "channel_default"
    LISTING = "listing"

    def __str__(self) -> str:
        return str(self.value)

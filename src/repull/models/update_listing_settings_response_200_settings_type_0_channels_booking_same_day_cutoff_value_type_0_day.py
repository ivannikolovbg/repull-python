from enum import Enum

class UpdateListingSettingsResponse200SettingsType0ChannelsBookingSameDayCutoffValueType0Day(str, Enum):
    NEXT_DAY = "next_day"
    SAME_DAY = "same_day"

    def __str__(self) -> str:
        return str(self.value)

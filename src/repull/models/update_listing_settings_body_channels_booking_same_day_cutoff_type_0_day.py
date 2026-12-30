from enum import Enum

class UpdateListingSettingsBodyChannelsBookingSameDayCutoffType0Day(str, Enum):
    NEXT_DAY = "next_day"
    SAME_DAY = "same_day"

    def __str__(self) -> str:
        return str(self.value)

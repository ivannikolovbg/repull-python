from enum import Enum

class UpdateAvailabilityAirbnbOnlyAvailabilityWriteChannelsItem(str, Enum):
    AIRBNB = "airbnb"

    def __str__(self) -> str:
        return str(self.value)

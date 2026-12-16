from enum import Enum

class UpdateAirbnbHouseRulesResponse200Type0DataRequestsSource(str, Enum):
    AIRBNB = "airbnb"
    LEGACY_SYNC = "legacy_sync"
    NONE = "none"

    def __str__(self) -> str:
        return str(self.value)

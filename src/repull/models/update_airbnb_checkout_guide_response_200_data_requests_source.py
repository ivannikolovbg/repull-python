from enum import Enum

class UpdateAirbnbCheckoutGuideResponse200DataRequestsSource(str, Enum):
    AIRBNB = "airbnb"
    LEGACY_SYNC = "legacy_sync"
    NONE = "none"

    def __str__(self) -> str:
        return str(self.value)

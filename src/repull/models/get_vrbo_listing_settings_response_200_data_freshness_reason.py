from enum import Enum

class GetVrboListingSettingsResponse200DataFreshnessReason(str, Enum):
    IMPORTING = "importing"
    OK = "ok"
    RECONNECT_REQUIRED = "reconnect_required"
    REFRESHING = "refreshing"

    def __str__(self) -> str:
        return str(self.value)

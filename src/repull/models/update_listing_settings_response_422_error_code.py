from enum import Enum

class UpdateListingSettingsResponse422ErrorCode(str, Enum):
    INVALID_PARAMS = "invalid_params"
    SETTINGS_NOT_APPLIED = "settings_not_applied"

    def __str__(self) -> str:
        return str(self.value)

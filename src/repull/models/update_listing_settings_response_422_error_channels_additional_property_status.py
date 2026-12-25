from enum import Enum

class UpdateListingSettingsResponse422ErrorChannelsAdditionalPropertyStatus(str, Enum):
    APPLIED = "applied"
    PARTIALLY_APPLIED = "partially_applied"
    REJECTED = "rejected"

    def __str__(self) -> str:
        return str(self.value)

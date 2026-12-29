from enum import Enum

class AirbnbSyncCategorySwitchResponseAction(str, Enum):
    SET_SYNC_CATEGORY = "set_sync_category"

    def __str__(self) -> str:
        return str(self.value)

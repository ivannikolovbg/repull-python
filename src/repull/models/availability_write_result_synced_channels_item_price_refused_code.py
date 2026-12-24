from enum import Enum

class AvailabilityWriteResultSyncedChannelsItemPriceRefusedCode(str, Enum):
    CURRENCY_CONVERSION_UNAVAILABLE = "currency_conversion_unavailable"
    CURRENCY_MISMATCH = "currency_mismatch"

    def __str__(self) -> str:
        return str(self.value)

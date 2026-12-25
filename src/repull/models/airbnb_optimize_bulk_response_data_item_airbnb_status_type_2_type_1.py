from enum import Enum

class AirbnbOptimizeBulkResponseDataItemAirbnbStatusType2Type1(str, Enum):
    CONFIRMED = "confirmed"
    FAILED = "failed"
    NOT_ENABLED = "not_enabled"
    PENDING = "pending"
    RETRYING = "retrying"
    ROLLED_BACK = "rolled_back"

    def __str__(self) -> str:
        return str(self.value)

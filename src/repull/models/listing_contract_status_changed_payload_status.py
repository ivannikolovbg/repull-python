from enum import Enum

class ListingContractStatusChangedPayloadStatus(str, Enum):
    ACTIVE = "active"
    CHECK_TIMED_OUT = "check_timed_out"
    DELETED = "deleted"
    FAILED = "failed"

    def __str__(self) -> str:
        return str(self.value)

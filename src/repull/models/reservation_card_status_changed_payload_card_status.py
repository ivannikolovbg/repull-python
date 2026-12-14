from enum import Enum

class ReservationCardStatusChangedPayloadCardStatus(str, Enum):
    CHECK_FAILED = "check_failed"
    INVALID = "invalid"
    PENDING_UPDATE = "pending_update"
    UNKNOWN = "unknown"
    VERIFIED = "verified"

    def __str__(self) -> str:
        return str(self.value)

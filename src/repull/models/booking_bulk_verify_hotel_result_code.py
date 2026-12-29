from enum import Enum

class BookingBulkVerifyHotelResultCode(str, Enum):
    AUTH_FAILURE = "auth_failure"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)

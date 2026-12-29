from enum import Enum

class BookingBulkVerifyHotelResultStatus(str, Enum):
    AWAITING_DESIGNATION = "awaiting_designation"
    CLAIMED = "claimed"
    ERROR = "error"
    INVALID_FORMAT = "invalid_format"
    NOT_FOUND = "not_found"
    PROPERTY_ALREADY_CONNECTED = "property_already_connected"

    def __str__(self) -> str:
        return str(self.value)

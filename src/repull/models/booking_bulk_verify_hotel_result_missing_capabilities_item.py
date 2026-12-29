from enum import Enum

class BookingBulkVerifyHotelResultMissingCapabilitiesItem(str, Enum):
    CONTENT = "content"
    MESSAGING = "messaging"
    RATES = "rates"
    RESERVATIONS = "reservations"

    def __str__(self) -> str:
        return str(self.value)

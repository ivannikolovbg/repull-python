from enum import Enum

class GetReservationVirtualCardResponse200Source(str, Enum):
    CHANNEL = "channel"
    EMAIL = "email"
    PARTNER_CENTRAL = "partner_central"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class ReservationPaymentCollectionCollectedBy(str, Enum):
    CHANNEL = "channel"
    PROPERTY = "property"

    def __str__(self) -> str:
        return str(self.value)

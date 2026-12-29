from enum import Enum

class CancelReservationResponse200PayoutAtStakeSourceType2Type1(str, Enum):
    AIRBNB_PRICING_SNAPSHOT = "airbnb_pricing_snapshot"
    RESERVATION = "reservation"

    def __str__(self) -> str:
        return str(self.value)

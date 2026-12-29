from enum import Enum

class UpdateAirbnbListingFeesResponse200FeesItemChargePeriod(str, Enum):
    PER_BOOKING = "PER_BOOKING"
    PER_NIGHT = "PER_NIGHT"

    def __str__(self) -> str:
        return str(self.value)

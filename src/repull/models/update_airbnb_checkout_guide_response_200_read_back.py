from enum import Enum

class UpdateAirbnbCheckoutGuideResponse200ReadBack(str, Enum):
    UNAVAILABLE = "unavailable"

    def __str__(self) -> str:
        return str(self.value)

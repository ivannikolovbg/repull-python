from enum import Enum

class LengthOfStayCapabilitiesDiscountMinNightsAirbnb(str, Enum):
    ANY = "any"

    def __str__(self) -> str:
        return str(self.value)

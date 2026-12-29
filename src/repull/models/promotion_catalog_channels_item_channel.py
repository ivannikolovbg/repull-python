from enum import Enum

class PromotionCatalogChannelsItemChannel(str, Enum):
    AIRBNB = "airbnb"
    BOOKING = "booking"
    EXPEDIA = "expedia"

    def __str__(self) -> str:
        return str(self.value)

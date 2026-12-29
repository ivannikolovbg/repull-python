from enum import Enum

class UpdateListingPromotionChannel(str, Enum):
    EXPEDIA = "expedia"

    def __str__(self) -> str:
        return str(self.value)

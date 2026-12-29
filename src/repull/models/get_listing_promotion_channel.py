from enum import Enum

class GetListingPromotionChannel(str, Enum):
    EXPEDIA = "expedia"

    def __str__(self) -> str:
        return str(self.value)

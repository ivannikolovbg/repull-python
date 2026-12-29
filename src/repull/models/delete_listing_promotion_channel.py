from enum import Enum

class DeleteListingPromotionChannel(str, Enum):
    EXPEDIA = "expedia"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class PublishListingExpediaBodyHostType(str, Enum):
    PRIVATE = "private"
    PROFESSIONAL = "professional"

    def __str__(self) -> str:
        return str(self.value)

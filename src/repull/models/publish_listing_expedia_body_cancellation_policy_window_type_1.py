from enum import Enum

class PublishListingExpediaBodyCancellationPolicyWindowType1(str, Enum):
    NONREFUNDABLE = "nonrefundable"

    def __str__(self) -> str:
        return str(self.value)

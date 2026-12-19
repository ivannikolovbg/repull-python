from enum import Enum

class GetListingBaseRatesChannel(str, Enum):
    VRBO = "vrbo"

    def __str__(self) -> str:
        return str(self.value)

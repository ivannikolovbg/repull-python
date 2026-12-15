from enum import Enum

class SetLengthOfStayPricesResponse200DataResultsItemApplied(str, Enum):
    UNVERIFIED = "unverified"

    def __str__(self) -> str:
        return str(self.value)

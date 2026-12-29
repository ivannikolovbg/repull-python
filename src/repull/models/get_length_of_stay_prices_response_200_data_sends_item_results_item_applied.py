from enum import Enum

class GetLengthOfStayPricesResponse200DataSendsItemResultsItemApplied(str, Enum):
    UNVERIFIED = "unverified"

    def __str__(self) -> str:
        return str(self.value)

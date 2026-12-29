from enum import Enum

class GetLengthOfStayPricesResponse200DataSendsItemResultsItemStatus(str, Enum):
    ACCEPTED = "accepted"
    FAILED = "failed"

    def __str__(self) -> str:
        return str(self.value)

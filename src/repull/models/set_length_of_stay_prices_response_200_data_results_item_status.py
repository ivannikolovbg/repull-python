from enum import Enum

class SetLengthOfStayPricesResponse200DataResultsItemStatus(str, Enum):
    ACCEPTED = "accepted"
    FAILED = "failed"

    def __str__(self) -> str:
        return str(self.value)

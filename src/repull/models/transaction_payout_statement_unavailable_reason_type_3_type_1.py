from enum import Enum

class TransactionPayoutStatementUnavailableReasonType3Type1(str, Enum):
    COVERS_INACTIVE_LISTINGS = "covers_inactive_listings"

    def __str__(self) -> str:
        return str(self.value)

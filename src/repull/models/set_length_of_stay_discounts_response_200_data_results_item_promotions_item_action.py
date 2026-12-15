from enum import Enum

class SetLengthOfStayDiscountsResponse200DataResultsItemPromotionsItemAction(str, Enum):
    CREATED = "created"
    FAILED = "failed"
    REMOVED = "removed"
    UNCHANGED = "unchanged"
    UPDATED = "updated"

    def __str__(self) -> str:
        return str(self.value)

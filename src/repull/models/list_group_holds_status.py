from enum import Enum

class ListGroupHoldsStatus(str, Enum):
    CONFIRMED = "confirmed"
    INQUIRY = "inquiry"
    TENTATIVE = "tentative"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class GroupHoldCreateRequestStatus(str, Enum):
    CONFIRMED = "confirmed"
    INQUIRY = "inquiry"
    TENTATIVE = "tentative"

    def __str__(self) -> str:
        return str(self.value)

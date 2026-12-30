from enum import Enum

class ListCardsStatus(str, Enum):
    ACTIVE = "active"
    DELETED = "deleted"
    EXPIRED = "expired"

    def __str__(self) -> str:
        return str(self.value)

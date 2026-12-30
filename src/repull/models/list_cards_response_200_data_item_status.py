from enum import Enum

class ListCardsResponse200DataItemStatus(str, Enum):
    ACTIVE = "active"
    DELETED = "deleted"
    EXPIRED = "expired"
    VAULT_SUSPENDED = "vault_suspended"

    def __str__(self) -> str:
        return str(self.value)

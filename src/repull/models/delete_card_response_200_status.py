from enum import Enum

class DeleteCardResponse200Status(str, Enum):
    ACTIVE = "active"
    DELETED = "deleted"
    EXPIRED = "expired"
    VAULT_SUSPENDED = "vault_suspended"

    def __str__(self) -> str:
        return str(self.value)

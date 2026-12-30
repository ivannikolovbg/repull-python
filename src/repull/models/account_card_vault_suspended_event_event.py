from enum import Enum

class AccountCardVaultSuspendedEventEvent(str, Enum):
    ACCOUNT_CARD_VAULT_SUSPENDED = "account.card_vault.suspended"

    def __str__(self) -> str:
        return str(self.value)

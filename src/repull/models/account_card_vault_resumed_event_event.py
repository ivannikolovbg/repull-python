from enum import Enum

class AccountCardVaultResumedEventEvent(str, Enum):
    ACCOUNT_CARD_VAULT_RESUMED = "account.card_vault.resumed"

    def __str__(self) -> str:
        return str(self.value)

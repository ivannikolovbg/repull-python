from enum import Enum

class GetExpediaConnectionResponse200DataAccountsItemCodeRequiredKind(str, Enum):
    MFA = "mfa"
    SIGN_IN = "sign_in"

    def __str__(self) -> str:
        return str(self.value)

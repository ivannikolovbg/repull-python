from enum import Enum

class GetExpediaLoginStatusResponse200CodeKind(str, Enum):
    MFA = "mfa"
    SIGN_IN = "sign_in"

    def __str__(self) -> str:
        return str(self.value)

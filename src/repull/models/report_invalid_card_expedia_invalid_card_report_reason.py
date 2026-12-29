from enum import Enum

class ReportInvalidCardExpediaInvalidCardReportReason(str, Enum):
    INSUFFICIENT_FUNDS = "insufficient_funds"
    INVALID_ACCOUNT = "invalid_account"
    INVALID_CARD_NUMBER = "invalid_card_number"
    INVALID_EXPIRATION_DATE = "invalid_expiration_date"
    INVALID_SECURITY_CODE = "invalid_security_code"
    OTHER = "other"

    def __str__(self) -> str:
        return str(self.value)

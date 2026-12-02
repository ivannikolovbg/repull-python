from enum import Enum

class GetExpediaLoginStatusResponse200Status(str, Enum):
    ACTIVE = "active"
    AWAITING_MFA = "awaiting_mfa"
    AWAITING_OTP = "awaiting_otp"
    AWAITING_OTP_EXPIRED = "awaiting_otp_expired"
    CONNECTING = "connecting"
    ERROR = "error"
    EXPIRED = "expired"
    MFA_SETUP_REQUIRED = "mfa_setup_required"
    PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)

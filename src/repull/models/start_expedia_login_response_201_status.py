from enum import Enum

class StartExpediaLoginResponse201Status(str, Enum):
    ACTIVE = "active"
    AWAITING_OTP = "awaiting_otp"
    CONNECTING = "connecting"
    ERROR = "error"

    def __str__(self) -> str:
        return str(self.value)

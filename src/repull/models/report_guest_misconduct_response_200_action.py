from enum import Enum

class ReportGuestMisconductResponse200Action(str, Enum):
    CANCEL_INVALID_CARD = "cancel_invalid_card"
    GUEST_MISCONDUCT = "guest_misconduct"
    INVALID_CARD = "invalid_card"
    NO_SHOW = "no_show"

    def __str__(self) -> str:
        return str(self.value)

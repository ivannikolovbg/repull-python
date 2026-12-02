from enum import Enum

class ActOnExpediaReservationBodyAction(str, Enum):
    ACCEPT = "accept"
    CANCEL = "cancel"
    CANCEL_PAYMENT = "cancel_payment"
    CHARGE = "charge"
    CONFIRM = "confirm"
    DECLINE = "decline"
    MARK_CANCELLED = "mark_cancelled"
    NO_SHOW = "no_show"
    REFUND = "refund"
    RESEND_PAYMENT_REQUEST = "resend_payment_request"
    VR_CANCEL = "vr_cancel"

    def __str__(self) -> str:
        return str(self.value)

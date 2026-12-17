from enum import Enum

class ListReservationsStatus(str, Enum):
    ACCEPTED = "accepted"
    CANCELLED = "cancelled"
    COMPLETED = "completed"
    CONFIRMED = "confirmed"
    DENIED = "denied"
    EXPIRED = "expired"
    FAILED_VERIFICATION = "failed_verification"
    PENDING = "pending"
    REQUEST_VOIDED = "request_voided"

    def __str__(self) -> str:
        return str(self.value)

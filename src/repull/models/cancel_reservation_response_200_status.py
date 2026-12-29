from enum import Enum

class CancelReservationResponse200Status(str, Enum):
    CANCELLATION_REQUESTED = "cancellation_requested"
    CANCELLED = "cancelled"

    def __str__(self) -> str:
        return str(self.value)

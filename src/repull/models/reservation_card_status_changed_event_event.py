from enum import Enum

class ReservationCardStatusChangedEventEvent(str, Enum):
    RESERVATION_CARD_STATUS_CHANGED = "reservation.card.status_changed"

    def __str__(self) -> str:
        return str(self.value)

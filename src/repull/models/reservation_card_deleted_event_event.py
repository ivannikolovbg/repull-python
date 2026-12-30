from enum import Enum

class ReservationCardDeletedEventEvent(str, Enum):
    RESERVATION_CARD_DELETED = "reservation.card.deleted"

    def __str__(self) -> str:
        return str(self.value)

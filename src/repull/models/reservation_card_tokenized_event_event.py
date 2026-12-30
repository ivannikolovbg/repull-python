from enum import Enum

class ReservationCardTokenizedEventEvent(str, Enum):
    RESERVATION_CARD_TOKENIZED = "reservation.card.tokenized"

    def __str__(self) -> str:
        return str(self.value)

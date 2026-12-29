from enum import Enum

class DeclineReservationRequestBodyReason(str, Enum):
    DATES_NOT_AVAILABLE = "dates_not_available"
    DIFFERENT_DATES_NEEDED = "different_dates_needed"
    LISTING_NOT_READY = "listing_not_ready"
    NOT_A_GOOD_FIT = "not_a_good_fit"
    NOT_COMFORTABLE = "not_comfortable"
    OTHER = "other"
    SPAM = "spam"
    WAITING_FOR_BETTER_RESERVATION = "waiting_for_better_reservation"

    def __str__(self) -> str:
        return str(self.value)

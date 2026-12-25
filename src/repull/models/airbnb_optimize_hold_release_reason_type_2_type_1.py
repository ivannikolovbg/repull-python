from enum import Enum

class AirbnbOptimizeHoldReleaseReasonType2Type1(str, Enum):
    BOOKING_PERIOD_OVER = "booking_period_over"
    OPPORTUNITY_CHANGED = "opportunity_changed"
    OPPORTUNITY_GONE = "opportunity_gone"
    OPTED_OUT = "opted_out"
    OTHER = "other"
    REDECIDED = "redecided"
    ROLLED_BACK = "rolled_back"

    def __str__(self) -> str:
        return str(self.value)

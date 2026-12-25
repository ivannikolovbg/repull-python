from enum import Enum

class KeptClosedNightReason(str, Enum):
    AIRBNB_EXCLUSIVE = "airbnb_exclusive"
    CHANNEL_CLOSE_OUT = "channel_close_out"
    RESERVATION_HOLDS_NIGHT = "reservation_holds_night"

    def __str__(self) -> str:
        return str(self.value)

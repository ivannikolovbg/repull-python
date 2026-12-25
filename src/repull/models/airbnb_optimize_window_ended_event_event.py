from enum import Enum

class AirbnbOptimizeWindowEndedEventEvent(str, Enum):
    AIRBNB_OPTIMIZE_WINDOW_ENDED = "airbnb.optimize.window_ended"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class AirbnbOptimizeWindowStartedEventEvent(str, Enum):
    AIRBNB_OPTIMIZE_WINDOW_STARTED = "airbnb.optimize.window_started"

    def __str__(self) -> str:
        return str(self.value)

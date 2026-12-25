from enum import Enum

class AirbnbOptimizeWindowObjectChannel(str, Enum):
    AIRBNB = "airbnb"

    def __str__(self) -> str:
        return str(self.value)

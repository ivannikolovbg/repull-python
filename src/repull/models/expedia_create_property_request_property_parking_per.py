from enum import Enum

class ExpediaCreatePropertyRequestPropertyParkingPer(str, Enum):
    DAY = "day"
    NIGHT = "night"
    STAY = "stay"
    WEEK = "week"

    def __str__(self) -> str:
        return str(self.value)

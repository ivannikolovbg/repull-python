from enum import Enum

class RatePlanPricingModelType2Type1(str, Enum):
    OCCUPANCY_BASED = "occupancy_based"
    PER_DAY = "per_day"

    def __str__(self) -> str:
        return str(self.value)

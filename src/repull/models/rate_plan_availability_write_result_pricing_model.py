from enum import Enum

class RatePlanAvailabilityWriteResultPricingModel(str, Enum):
    OCCUPANCY_BASED = "occupancy_based"
    PER_DAY = "per_day"

    def __str__(self) -> str:
        return str(self.value)

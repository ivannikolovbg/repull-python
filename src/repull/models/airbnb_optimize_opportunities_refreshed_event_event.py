from enum import Enum

class AirbnbOptimizeOpportunitiesRefreshedEventEvent(str, Enum):
    AIRBNB_OPTIMIZE_OPPORTUNITIES_REFRESHED = "airbnb.optimize.opportunities_refreshed"

    def __str__(self) -> str:
        return str(self.value)

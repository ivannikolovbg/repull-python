from enum import Enum

class QuotePricingSource(str, Enum):
    LISTING = "listing"
    PMS = "pms"
    WEBSITE = "website"

    def __str__(self) -> str:
        return str(self.value)

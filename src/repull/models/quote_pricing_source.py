from enum import Enum

class QuotePricingSource(str, Enum):
    LISTING = "listing"
    WEBSITE = "website"

    def __str__(self) -> str:
        return str(self.value)

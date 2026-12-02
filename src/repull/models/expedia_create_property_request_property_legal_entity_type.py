from enum import Enum

class ExpediaCreatePropertyRequestPropertyLegalEntityType(str, Enum):
    BUSINESS = "BUSINESS"
    INDIVIDUAL = "INDIVIDUAL"

    def __str__(self) -> str:
        return str(self.value)

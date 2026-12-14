from enum import Enum

class ReportInvalidCardResponse200Status(str, Enum):
    CANCELLED = "cancelled"
    REPORTED = "reported"

    def __str__(self) -> str:
        return str(self.value)

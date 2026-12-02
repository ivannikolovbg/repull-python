from enum import Enum

class UpdateExpediaListingPaymentTermsResponse202Status(str, Enum):
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)

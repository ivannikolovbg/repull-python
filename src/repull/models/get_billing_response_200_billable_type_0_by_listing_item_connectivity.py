from enum import Enum

class GetBillingResponse200BillableType0ByListingItemConnectivity(str, Enum):
    OTA = "ota"
    PMS = "pms"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class RatePlanCatalogResponseDataChannelsItemDerivedKindsItem(str, Enum):
    NON_REFUNDABLE = "non_refundable"
    PACKAGE = "package"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class StartConnectionImportResponse200DataScope(str, Enum):
    FULL = "full"
    LISTINGS = "listings"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class BookingContentResponseSource(str, Enum):
    EXTRANET = "extranet"

    def __str__(self) -> str:
        return str(self.value)

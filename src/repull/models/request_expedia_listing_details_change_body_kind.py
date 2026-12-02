from enum import Enum

class RequestExpediaListingDetailsChangeBodyKind(str, Enum):
    NAME = "name"
    PHONE = "phone"

    def __str__(self) -> str:
        return str(self.value)

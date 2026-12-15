from enum import Enum

class AirbnbSetupBodyType(str, Enum):
    BNB = "BNB"
    SERVICED_APARTMENT = "SERVICED_APARTMENT"

    def __str__(self) -> str:
        return str(self.value)

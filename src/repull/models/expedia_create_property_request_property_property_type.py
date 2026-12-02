from enum import Enum

class ExpediaCreatePropertyRequestPropertyPropertyType(str, Enum):
    APARTHOTEL = "aparthotel"
    APARTMENT = "apartment"
    CONDO = "condo"
    HOTEL = "hotel"

    def __str__(self) -> str:
        return str(self.value)

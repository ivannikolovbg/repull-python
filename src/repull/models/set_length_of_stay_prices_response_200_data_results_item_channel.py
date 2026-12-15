from enum import Enum

class SetLengthOfStayPricesResponse200DataResultsItemChannel(str, Enum):
    AIRBNB = "airbnb"
    BOOKING = "booking"

    def __str__(self) -> str:
        return str(self.value)

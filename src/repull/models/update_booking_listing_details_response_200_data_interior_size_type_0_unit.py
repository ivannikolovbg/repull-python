from enum import Enum

class UpdateBookingListingDetailsResponse200DataInteriorSizeType0Unit(str, Enum):
    SQFT = "sqft"
    SQM = "sqm"

    def __str__(self) -> str:
        return str(self.value)

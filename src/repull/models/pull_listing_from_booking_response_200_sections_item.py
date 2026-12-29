from enum import Enum

class PullListingFromBookingResponse200SectionsItem(str, Enum):
    DESCRIPTION = "description"
    DETAILS = "details"
    PHOTOS = "photos"
    POLICIES = "policies"
    ROOMS = "rooms"

    def __str__(self) -> str:
        return str(self.value)

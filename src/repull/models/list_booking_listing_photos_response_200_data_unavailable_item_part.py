from enum import Enum

class ListBookingListingPhotosResponse200DataUnavailableItemPart(str, Enum):
    GALLERY = "gallery"
    ROOM_GALLERY = "room_gallery"
    TAGS = "tags"

    def __str__(self) -> str:
        return str(self.value)

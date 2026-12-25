from enum import Enum

class UpdateBookingListingRoomsBodyRoomsItemRoomType(str, Enum):
    BEDROOM = "bedroom"
    LIVING_ROOM = "living_room"
    STUDIO = "studio"

    def __str__(self) -> str:
        return str(self.value)

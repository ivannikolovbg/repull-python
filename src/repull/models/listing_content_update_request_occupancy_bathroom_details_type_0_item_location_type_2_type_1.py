from enum import Enum

class ListingContentUpdateRequestOccupancyBathroomDetailsType0ItemLocationType2Type1(str, Enum):
    DOWN_THE_HALL = "down_the_hall"
    ENSUITE = "ensuite"
    INSIDE_THE_UNIT = "inside_the_unit"
    IN_THE_HALLWAY = "in_the_hallway"
    NEXT_DOOR = "next_door"
    OPPOSITE_THE_ROOM = "opposite_the_room"
    OTHER = "other"

    def __str__(self) -> str:
        return str(self.value)

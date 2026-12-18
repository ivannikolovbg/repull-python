from enum import Enum

class BookingRoomSettingsResponseChangedItem(str, Enum):
    BATHROOMS = "bathrooms"
    NAME = "name"
    OCCUPANCY = "occupancy"

    def __str__(self) -> str:
        return str(self.value)

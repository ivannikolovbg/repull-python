from enum import Enum

class UpdateAirbnbPropertyPhotoResponse200PhotosItemCollection(str, Enum):
    ADDITIONAL = "additional"
    OVERVIEW = "overview"

    def __str__(self) -> str:
        return str(self.value)

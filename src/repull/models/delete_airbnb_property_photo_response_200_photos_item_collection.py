from enum import Enum

class DeleteAirbnbPropertyPhotoResponse200PhotosItemCollection(str, Enum):
    ADDITIONAL = "additional"
    OVERVIEW = "overview"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class ListAirbnbPropertyPhotosResponse200PhotosItemCollection(str, Enum):
    ADDITIONAL = "additional"
    OVERVIEW = "overview"

    def __str__(self) -> str:
        return str(self.value)

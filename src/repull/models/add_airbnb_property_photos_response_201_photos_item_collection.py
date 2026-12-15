from enum import Enum

class AddAirbnbPropertyPhotosResponse201PhotosItemCollection(str, Enum):
    ADDITIONAL = "additional"
    OVERVIEW = "overview"

    def __str__(self) -> str:
        return str(self.value)

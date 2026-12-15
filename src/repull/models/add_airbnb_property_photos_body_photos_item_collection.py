from enum import Enum

class AddAirbnbPropertyPhotosBodyPhotosItemCollection(str, Enum):
    ADDITIONAL = "additional"
    OVERVIEW = "overview"

    def __str__(self) -> str:
        return str(self.value)

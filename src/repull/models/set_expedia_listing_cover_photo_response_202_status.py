from enum import Enum

class SetExpediaListingCoverPhotoResponse202Status(str, Enum):
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)

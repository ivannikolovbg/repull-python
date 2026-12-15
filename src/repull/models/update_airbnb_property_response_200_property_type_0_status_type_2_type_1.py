from enum import Enum

class UpdateAirbnbPropertyResponse200PropertyType0StatusType2Type1(str, Enum):
    ACTIVATED = "activated"
    DELETED = "deleted"
    IN_PROGRESS = "in_progress"
    PUBLISHED = "published"

    def __str__(self) -> str:
        return str(self.value)

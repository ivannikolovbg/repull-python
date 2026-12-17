from enum import Enum

class GetReservationInclude(str, Enum):
    CHANNEL_DATA = "channel_data"

    def __str__(self) -> str:
        return str(self.value)

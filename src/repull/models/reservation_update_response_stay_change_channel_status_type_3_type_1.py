from enum import Enum

class ReservationUpdateResponseStayChangeChannelStatusType3Type1(str, Enum):
    ENQUEUED = "enqueued"
    OK = "ok"

    def __str__(self) -> str:
        return str(self.value)

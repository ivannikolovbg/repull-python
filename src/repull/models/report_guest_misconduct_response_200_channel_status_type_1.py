from enum import Enum

class ReportGuestMisconductResponse200ChannelStatusType1(str, Enum):
    ENQUEUED = "enqueued"
    OK = "ok"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class ReportInvalidCardResponse200ChannelStatusType2Type1(str, Enum):
    ENQUEUED = "enqueued"
    OK = "ok"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class ReportInvalidCardResponse200ChannelStatusType3Type1(str, Enum):
    ENQUEUED = "enqueued"
    OK = "ok"

    def __str__(self) -> str:
        return str(self.value)

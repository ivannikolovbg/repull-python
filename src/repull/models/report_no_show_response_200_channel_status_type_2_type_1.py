from enum import Enum

class ReportNoShowResponse200ChannelStatusType2Type1(str, Enum):
    ENQUEUED = "enqueued"
    OK = "ok"

    def __str__(self) -> str:
        return str(self.value)

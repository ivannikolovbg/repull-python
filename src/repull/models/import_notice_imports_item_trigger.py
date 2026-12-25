from enum import Enum

class ImportNoticeImportsItemTrigger(str, Enum):
    CONNECT = "connect"
    MAPPING = "mapping"
    RECONNECT = "reconnect"

    def __str__(self) -> str:
        return str(self.value)

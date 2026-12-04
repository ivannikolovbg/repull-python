from enum import Enum

class StartConnectionImportResponse202DataStatus(str, Enum):
    QUEUED = "queued"
    RUNNING = "running"
    UP_TO_DATE = "up_to_date"

    def __str__(self) -> str:
        return str(self.value)

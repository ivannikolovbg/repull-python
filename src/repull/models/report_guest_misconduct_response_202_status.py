from enum import Enum

class ReportGuestMisconductResponse202Status(str, Enum):
    RUNNING = "running"

    def __str__(self) -> str:
        return str(self.value)

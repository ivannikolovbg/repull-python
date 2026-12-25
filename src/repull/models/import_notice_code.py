from enum import Enum

class ImportNoticeCode(str, Enum):
    IMPORT_IN_PROGRESS = "import_in_progress"

    def __str__(self) -> str:
        return str(self.value)

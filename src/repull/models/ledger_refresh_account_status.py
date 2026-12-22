from enum import Enum

class LedgerRefreshAccountStatus(str, Enum):
    FAILED = "failed"
    QUEUED = "queued"
    REFRESHED = "refreshed"
    SKIPPED = "skipped"

    def __str__(self) -> str:
        return str(self.value)

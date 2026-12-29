from enum import Enum

class CancelReservationResponse200ReasonCode(str, Enum):
    CALENDAR_CONFLICT = "calendar_conflict"
    MAINTENANCE_ISSUE = "maintenance_issue"
    OTHER = "other"
    UNABLE_TO_HOST = "unable_to_host"

    def __str__(self) -> str:
        return str(self.value)

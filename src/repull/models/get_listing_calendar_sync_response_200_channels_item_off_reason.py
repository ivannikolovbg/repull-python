from enum import Enum

class GetListingCalendarSyncResponse200ChannelsItemOffReason(str, Enum):
    CALENDAR_MANAGED_ELSEWHERE = "calendar_managed_elsewhere"
    PMS_CALENDAR_WRITE_UNSUPPORTED = "pms_calendar_write_unsupported"
    PMS_LINK_INACTIVE = "pms_link_inactive"
    PMS_WRITE_POLICY_OFF = "pms_write_policy_off"

    def __str__(self) -> str:
        return str(self.value)

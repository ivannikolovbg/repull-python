from enum import Enum

class ExpediaPropertyUpdateCheckInOutSelfCheckIn(str, Enum):
    ACCESSCODE = "accessCode"
    EXPRESSCHECKIN = "expressCheckIn"
    KEYRETRIEVAL = "keyRetrieval"
    LOCKBOX = "lockBox"
    SMARTLOCKCODE = "smartLockCode"

    def __str__(self) -> str:
        return str(self.value)

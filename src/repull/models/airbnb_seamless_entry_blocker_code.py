from enum import Enum

class AirbnbSeamlessEntryBlockerCode(str, Enum):
    SEAMLESS_ENTRY_BACKUP_INSTRUCTION_MISSING = "seamless_entry_backup_instruction_missing"
    SEAMLESS_ENTRY_NOT_ENABLED = "seamless_entry_not_enabled"
    SEAMLESS_ENTRY_NO_LOCK = "seamless_entry_no_lock"
    SEAMLESS_ENTRY_READ_ONLY_CONNECTION = "seamless_entry_read_only_connection"

    def __str__(self) -> str:
        return str(self.value)

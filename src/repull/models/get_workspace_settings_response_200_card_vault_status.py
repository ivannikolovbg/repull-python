from enum import Enum

class GetWorkspaceSettingsResponse200CardVaultStatus(str, Enum):
    ACTIVE = "active"
    OFF = "off"
    SUSPENDED = "suspended"

    def __str__(self) -> str:
        return str(self.value)

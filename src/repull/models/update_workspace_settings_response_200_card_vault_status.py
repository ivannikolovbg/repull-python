from enum import Enum

class UpdateWorkspaceSettingsResponse200CardVaultStatus(str, Enum):
    ACTIVE = "active"
    OFF = "off"
    SUSPENDED = "suspended"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class CreateWebhookBodyWorkspaceScope(str, Enum):
    ALL = "all"
    ATTACHED = "attached"

    def __str__(self) -> str:
        return str(self.value)

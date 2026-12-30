from enum import Enum

class GetCardResponse200RevealsItemKind(str, Enum):
    PCI_SESSION = "pci_session"
    REVEAL = "reveal"

    def __str__(self) -> str:
        return str(self.value)

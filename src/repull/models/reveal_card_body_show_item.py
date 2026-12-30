from enum import Enum

class RevealCardBodyShowItem(str, Enum):
    CARD = "card"
    CVC = "cvc"

    def __str__(self) -> str:
        return str(self.value)

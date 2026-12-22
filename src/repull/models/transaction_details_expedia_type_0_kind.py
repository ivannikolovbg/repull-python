from enum import Enum

class TransactionDetailsExpediaType0Kind(str, Enum):
    INVOICE = "invoice"
    PAYMENT = "payment"

    def __str__(self) -> str:
        return str(self.value)

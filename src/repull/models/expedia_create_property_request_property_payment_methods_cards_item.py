from enum import Enum

class ExpediaCreatePropertyRequestPropertyPaymentMethodsCardsItem(str, Enum):
    AMERICANEXPRESS = "americanExpress"
    CARTEBLANCHE = "carteBlanche"
    DEBIT = "debit"
    DINERSCLUB = "dinersClub"
    DISCOVER = "discover"
    JCB = "jcb"
    MASTERCARD = "mastercard"
    UNIONPAY = "unionPay"
    VISA = "visa"

    def __str__(self) -> str:
        return str(self.value)

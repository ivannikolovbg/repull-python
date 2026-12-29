from enum import Enum

class GetBookingChargesResponse200DataPropertyChargesItemChargePeriodsItemConfigurationType0AmountMode(str, Enum):
    INCALCULABLE = "INCALCULABLE"
    PERCENTAGE = "PERCENTAGE"
    PER_NIGHT = "PER_NIGHT"
    PER_PERSON_PER_NIGHT = "PER_PERSON_PER_NIGHT"
    PER_PERSON_PER_STAY = "PER_PERSON_PER_STAY"
    PER_STAY = "PER_STAY"

    def __str__(self) -> str:
        return str(self.value)

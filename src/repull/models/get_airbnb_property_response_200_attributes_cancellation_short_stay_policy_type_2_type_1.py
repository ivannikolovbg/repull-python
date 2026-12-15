from enum import Enum

class GetAirbnbPropertyResponse200AttributesCancellationShortStayPolicyType2Type1(str, Enum):
    FIRM = "firm"
    FLEXIBLE = "flexible"
    MODERATE = "moderate"
    STRICT = "strict"
    SUPER_STRICT = "super_strict"

    def __str__(self) -> str:
        return str(self.value)

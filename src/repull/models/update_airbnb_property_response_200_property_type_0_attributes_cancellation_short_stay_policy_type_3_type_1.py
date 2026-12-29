from enum import Enum

class UpdateAirbnbPropertyResponse200PropertyType0AttributesCancellationShortStayPolicyType3Type1(str, Enum):
    FIRM = "firm"
    FLEXIBLE = "flexible"
    LIMITED = "limited"
    MODERATE = "moderate"
    STRICT = "strict"
    SUPER_STRICT = "super_strict"

    def __str__(self) -> str:
        return str(self.value)

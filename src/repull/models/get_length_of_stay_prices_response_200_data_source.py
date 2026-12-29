from enum import Enum

class GetLengthOfStayPricesResponse200DataSource(str, Enum):
    REPULL_COPY = "repull_copy"

    def __str__(self) -> str:
        return str(self.value)

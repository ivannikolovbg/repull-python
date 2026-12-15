from enum import Enum

class UploadAirbnbListingContractResponse202DataState(str, Enum):
    IN_REVIEW = "in_review"

    def __str__(self) -> str:
        return str(self.value)

from enum import Enum

class SetAirbnbListingContractReasonsResponse200DataPendingUploadsItemState(str, Enum):
    IN_REVIEW = "in_review"
    UPLOADING = "uploading"

    def __str__(self) -> str:
        return str(self.value)

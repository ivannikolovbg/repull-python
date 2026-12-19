from enum import Enum

class ReplyToReviewResponse201ReplyStatusType3Type1(str, Enum):
    PENDING = "pending"
    PUBLISHED = "published"
    REJECTED = "rejected"

    def __str__(self) -> str:
        return str(self.value)

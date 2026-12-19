from enum import Enum

class ReviewReplyStatusType3Type1(str, Enum):
    PENDING = "pending"
    PUBLISHED = "published"
    REJECTED = "rejected"

    def __str__(self) -> str:
        return str(self.value)

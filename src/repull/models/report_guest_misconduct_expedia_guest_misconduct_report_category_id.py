from enum import Enum

class ReportGuestMisconductExpediaGuestMisconductReportCategoryId(str, Enum):
    AGGRESSIVE_BEHAVIOR = "aggressive_behavior"
    DAMAGED_PROPERTY = "damaged_property"
    DRUG_ACTIVITY = "drug_activity"
    FRAUD = "fraud"
    VIOLATED_POLICIES = "violated_policies"

    def __str__(self) -> str:
        return str(self.value)

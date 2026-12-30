from enum import Enum

class ReservationMealPlanCode(str, Enum):
    ALL_INCLUSIVE = "all_inclusive"
    BREAKFAST = "breakfast"
    BREAKFAST_AND_LUNCH = "breakfast_and_lunch"
    DINNER = "dinner"
    FULL_BOARD = "full_board"
    HALF_BOARD = "half_board"
    LUNCH = "lunch"
    LUNCH_AND_DINNER = "lunch_and_dinner"
    NONE = "none"
    OTHER = "other"

    def __str__(self) -> str:
        return str(self.value)

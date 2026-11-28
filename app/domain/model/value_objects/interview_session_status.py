from enum import StrEnum


class InterviewSessionStatus(StrEnum):
    ACTIVE = "active"
    READY_TO_COMPLETE = "ready_to_complete"
    COMPLETED = "completed"
    ABANDONED = "abandoned"

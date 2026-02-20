from pydantic import BaseModel
from typing import List, Literal

class Calendar(BaseModel):
    user_id: str
    busy_intervals: List[List[float]]  # [[start_hour, end_hour]]

class MeetingRequest(BaseModel):
    calendars: List[Calendar]
    duration_minutes: int
    priority: Literal["low", "medium", "high"]
    preferred_time: Literal["morning", "afternoon", "evening"]
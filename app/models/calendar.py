# from pydantic import BaseModel, Field
# from typing import List, Optional
# from datetime import datetime


# class Calendar(BaseModel):
#     start: datetime
#     end: datetime
#     all_day: bool = False
#     recurrence: Optional[str] = None  # e.g. "RRULE:FREQ=DAILY;COUNT=10"
#     timezone: Optional[str] = "UTC"
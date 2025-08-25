# from pydantic import Field
# from typing import List, Optional
# from models.node import Node

# class Event(Node):
#     type: str = Field(default="event", const=True)
#     location: Optional[str] = None
#     description: Optional[str] = None
#     attendees: List[str] = []
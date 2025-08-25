from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from models.enums import *
# from models.calendar import Calendar
# from models.event import Event 
from models.status_aggregation import *
from models.adapter import Adapter

class Node(BaseModel):
    id: str
    name: str
    type: NodeType
    description: Optional[str] = None
    location: Optional[str] = None
    story: Optional[str] = None
    parent_id: Optional[str] = None
    states: Dict[str, State] = {} 
    adapters: List[Adapter] = [] 
    events: Optional["Event"] = None
    rules: Optional[Dict[str, Any]] = None
    routes: List["Route"] = []

class Event(Node):
    type: str = "event"
    location: Optional[str] = None
    description: Optional[str] = None
    attendees: List[str] = []

class Site(Node):
    site_type: SiteType
    children: List[str] = []  # child node IDs
    aggregation_method: Optional[AggregationMethod] = None

class Artifact(Node):
    active_adapters: List[str] = []  # e.g. notification, support


class Route(BaseModel):
    id: str
    source_id: str
    target_id: str
    type: RouteType = RouteType.BIDIRECTIONAL

class Journey(BaseModel):
    id: str
    name: str
    singleton: bool = True
    start_node_id: str
    route_artifact_pairs: List[Dict[str, str]] = []  # {route_id, artifact_id}

# # Create a route
# route = Route(
#     id="route1",
#     source_id=site.id,
#     target_id=artifact.id,
#     type=RouteType.UNIDIRECTIONAL
# )

# # Define a journey
# journey = Journey(
#     id="journey1",
#     name="Kids Educational Tour",
#     singleton=False,
#     start_node_id=site.id,
#     route_artifact_pairs=[{"route_id": route.id, "artifact_id": artifact.id}]
# )
class Channel(BaseModel):
    id: str
    site_id: str
    subscribers: List[str] = []  # user IDs
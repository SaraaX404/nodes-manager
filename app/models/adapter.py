from pydantic import BaseModel
from typing import Dict, Any


class Adapter(BaseModel):
    name: str             # e.g. "gallery", "iot"
    service_url: str      # endpoint of the other microservice
    config: Dict[str, Any] = {}  # extra params, e.g. auth tokens, feature flags

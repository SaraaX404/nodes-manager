from models.enums import *
from typing import Any, Dict, Optional
from pydantic import BaseModel

class State(BaseModel):
    name: str
    type: StateType
    value: Any
    metadata: Optional[Dict[str, Any]] = None  # e.g. units, thresholds

class Aggregator(BaseModel):
    name: str                  # e.g. "total_capacity"
    method: AggregationMethod
    target_state: str           # which state to aggregate from children
    lambda_expr: Optional[str] = None  # if method == LAMBDA
    result: Optional[Any] = None       # computed value
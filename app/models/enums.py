from enum import Enum

class NodeType(str, Enum):
    SITE = "site"
    ARTIFACT = "artifact"


class SiteType(str, Enum):
    PHYSICAL = "physical"
    VIRTUAL = "virtual"


class AggregationMethod(str, Enum):
    SUM = "sum"
    AVG = "average"
    MAX = "max"
    MODE = "mode"
    LAMBDA = "lambda"


class RouteType(str, Enum):
    UNIDIRECTIONAL = "unidirectional"
    BIDIRECTIONAL = "bidirectional"

class StateType(str, Enum):
    BOOLEAN = "boolean"
    NUMBER = "number"
    STRING = "string"
    ENUM = "enum"  # e.g. OPEN / CLOSED / VACAN
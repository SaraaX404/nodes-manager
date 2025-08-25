from fastapi import APIRouter, HTTPException
from models.node import Node

router = APIRouter()

@router.post("/", response_model = Node)
def create(node_data: Node):
    return node_data

# gallery
# states
# till
# story
# validation - user compatibility
# Calendar
# notification

# site - node collection -> arifact

# event
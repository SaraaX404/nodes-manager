from typing import Optional, Dict, Any, List
from app.services.db import get_db


# Assumes a unique constraint on (node_id, name)


async def upsert_state(node_id: str, name: str, type_: str, value: Any, metadata: Optional[Dict[str, Any]]=None) -> dict:
    db = await get_db()
    row = await db.fetchrow(
    """
    INSERT INTO states (node_id, name, type, value, metadata)
    VALUES ($1,$2,$3,$4,$5)
    ON CONFLICT (node_id, name)
    DO UPDATE SET type=EXCLUDED.type, value=EXCLUDED.value, metadata=EXCLUDED.metadata
    RETURNING id, node_id, name, type, value, metadata
    """,
    node_id, name, type_, value, metadata,
    )
    return dict(row)


async def get_state(node_id: str, name: str) -> Optional[dict]:
    db = await get_db()
    row = await db.fetchrow(
    "SELECT * FROM states WHERE node_id=$1 AND name=$2",
    node_id, name,
    )
    return dict(row) if row else None


async def delete_state(node_id: str, name: str) -> bool:
    db = await get_db()
    row = await db.fetchrow(
    "DELETE FROM states WHERE node_id=$1 AND name=$2 RETURNING id",
    node_id, name,
    )
    return row is not None


async def list_states(node_id: str) -> List[dict]:
    db = await get_db()
    rows = await db.fetch("SELECT * FROM states WHERE node_id=$1 ORDER BY name", node_id)
    return [dict(r) for r in rows]
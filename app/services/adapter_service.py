from typing import Optional, List, Dict, Any
from app.services.db import get_db


async def insert_adapter(*, name: str, service_url: str, config: Optional[Dict[str, Any]]=None) -> dict:
    db = await get_db()
    row = await db.fetchrow(
    """
    INSERT INTO adapters (name, service_url, config)
    VALUES ($1,$2,COALESCE($3,'{}'::jsonb))
    ON CONFLICT (name, service_url) DO UPDATE SET config = EXCLUDED.config
    RETURNING id, name, service_url, config
    """,
    name, service_url, config,
    )
    return dict(row)


async def attach_adapter_to_node(node_id: str, adapter_id: int) -> bool:
    db = await get_db()
    row = await db.fetchrow(
    "INSERT INTO node_adapters (node_id, adapter_id) VALUES ($1,$2) ON CONFLICT DO NOTHING RETURNING node_id",
    node_id, adapter_id,
    )
    return row is not None


async def detach_adapter_from_node(node_id: str, adapter_id: int) -> bool:
    db = await get_db()
    row = await db.fetchrow(
    "DELETE FROM node_adapters WHERE node_id=$1 AND adapter_id=$2 RETURNING node_id",
    node_id, adapter_id,
    )
    return row is not None


async def list_node_adapters(node_id: str) -> List[dict]:
    db = await get_db()
    rows = await db.fetch(
    """
    SELECT a.* FROM node_adapters na
    JOIN adapters a ON a.id=na.adapter_id WHERE na.node_id=$1 ORDER BY a.name
    """,
    node_id,
    )
    return [dict(r) for r in rows]
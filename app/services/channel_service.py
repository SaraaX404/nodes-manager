# channel_service.py
from db import get_pool

async def create_channel(id: str, site_id: str, type: str, config: str = None):
    query = """
        INSERT INTO channels (id, site_id, type, config)
        VALUES ($1, $2, $3, $4)
        RETURNING *
    """
    pool = await get_pool()
    return await pool.fetchrow(query, id, site_id, type, config)

async def get_channel(id: str):
    query = "SELECT * FROM channels WHERE id=$1"
    pool = await get_pool()
    return await pool.fetchrow(query, id)

async def update_channel(id: str, config: str = None):
    query = """
        UPDATE channels
        SET config=$2
        WHERE id=$1
        RETURNING *
    """
    pool = await get_pool()
    return await pool.fetchrow(query, id, config)

async def delete_channel(id: str):
    query = "DELETE FROM channels WHERE id=$1"
    pool = await get_pool()
    await pool.execute(query, id)
    return {"status": "deleted", "id": id}

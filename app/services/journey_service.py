from db import get_pool

async def create_journey(id: str, start_node_id: str, end_node_id: str, rules: str = None):
    query = """
        INSERT INTO journeys (id, start_node_id, end_node_id, rules)
        VALUES ($1, $2, $3, $4)
        RETURNING *
    """
    pool = await get_pool()
    return await pool.fetchrow(query, id, start_node_id, end_node_id, rules)

async def get_journey(id: str):
    query = "SELECT * FROM journeys WHERE id=$1"
    pool = await get_pool()
    return await pool.fetchrow(query, id)

async def update_journey(id: str, rules: str = None):
    query = """
        UPDATE journeys
        SET rules=$2
        WHERE id=$1
        RETURNING *
    """
    pool = await get_pool()
    return await pool.fetchrow(query, id, rules)

async def delete_journey(id: str):
    query = "DELETE FROM journeys WHERE id=$1"
    pool = await get_pool()
    await pool.execute(query, id)
    return {"status": "deleted", "id": id}

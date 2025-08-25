from db import get_pool

async def create_route(id: str, source_node_id: str, target_node_id: str, conditions: str = None):
    query = """
        INSERT INTO routes (id, source_node_id, target_node_id, conditions)
        VALUES ($1, $2, $3, $4)
        RETURNING *
    """
    pool = await get_pool()
    return await pool.fetchrow(query, id, source_node_id, target_node_id, conditions)

async def get_route(id: str):
    query = "SELECT * FROM routes WHERE id=$1"
    pool = await get_pool()
    return await pool.fetchrow(query, id)

async def update_route(id: str, conditions: str = None):
    query = """
        UPDATE routes
        SET conditions=$2
        WHERE id=$1
        RETURNING *
    """
    pool = await get_pool()
    return await pool.fetchrow(query, id, conditions)

async def delete_route(id: str):
    query = "DELETE FROM routes WHERE id=$1"
    pool = await get_pool()
    await pool.execute(query, id)
    return {"status": "deleted", "id": id}

import asyncpg
import os


DB_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/site_and_facilities_service")
_pool: asyncpg.Pool | None = None


async def init_db() -> asyncpg.Pool:
    global _pool
    if _pool is None:
        _pool = await asyncpg.create_pool(dsn=DB_URL, min_size=1, max_size=10)
    return _pool


async def get_db() -> asyncpg.Pool:
    if _pool is None:
        return await init_db()
    return _pool
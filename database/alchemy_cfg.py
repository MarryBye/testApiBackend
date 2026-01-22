from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from database.entities.base import Base

from config import Settings

DATABASE_URL = f"postgresql+asyncpg://{Settings.Database.DB_USER}:{Settings.Database.DB_PASSWORD}@{Settings.Database.DB_HOST}:{Settings.Database.DB_PORT}/{Settings.Database.DB_NAME}"
ENGINE = create_async_engine(
    DATABASE_URL,
    echo = Settings.DEBUG,
    pool_size = Settings.Alchemy.POOL_SIZE,
    max_overflow = Settings.Alchemy.MAX_OVERFLOW,
)

session_factory = async_sessionmaker(ENGINE, expire_on_commit=False, class_=AsyncSession)

async def init_db() -> None:
    async with ENGINE.connect() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
        await conn.commit()
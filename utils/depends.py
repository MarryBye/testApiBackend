from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession
from database.alchemy_cfg import session_factory

class Dependants:
    @staticmethod
    async def database_session() -> AsyncGenerator[AsyncSession, None]:
        async with session_factory() as session:
            try:
                yield session
            finally:
                await session.close()
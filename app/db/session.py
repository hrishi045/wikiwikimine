from app.core.config import settings
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from fastapi import Depends


async def get_async_session():
    async_session = create_async_engine(
        settings.DB_URL,
        echo=True,
    )

    connection = async_session.connect()
    yield AsyncSession(connection)


async def get_db(async_session: AsyncSession = Depends(get_async_session)):
    async with async_session as session:
        yield session

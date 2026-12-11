from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

engine = create_async_engine("postgresql+asyncpg://postgres:postgres@localhost:5432/postgres")

asyncsession = async_sessionmaker(bind=engine, expire_on_commit=False)

async def get_session():
    async with asyncsession() as session:
        yield session

SessionDep = Annotated[AsyncSession, Depends(get_session)]
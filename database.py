import os
from sqlalchemy.ext.asyncio import async_sessionmaker,create_async_engine
from sqlalchemy.orm import DeclarativeBase

db_url="sqlite+aiosqlite:///./main.db"
engine=create_async_engine(db_url)

LocalSession=async_sessionmaker(engine,expire_on_commit=False)


class Base(DeclarativeBase):
    pass


async def get_db():
    async with LocalSession() as session:
        yield session


MEDIA_DIR='media'
os.makedirs(MEDIA_DIR,exist_ok=True)
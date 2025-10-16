from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker
from typing import AsyncGenerator

DATABASE_URL = "sqlite+aiosqlite:///books.db"

engine = create_async_engine(
    DATABASE_URL,
    echo=True,            # лог SQL-запросов
    future=True,
)

AsyncSessionLocal = sessionmaker(
    engine,
    expire_on_commit=False,
    class_=AsyncSession,
)

async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """Dependency для FastAPI — предоставляет асинхронную сессию."""
    async with AsyncSessionLocal() as session:
        yield session

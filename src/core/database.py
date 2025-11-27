import logging
from collections.abc import AsyncGenerator, AsyncIterator
from contextlib import asynccontextmanager

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from src.core.settings import Settings

logger = logging.getLogger(__name__)

settings = Settings()

async_engine = create_async_engine(
    settings.sqlite_db_url,
    echo=settings.debug,
    pool_size=20,
    max_overflow=10,
    pool_timeout=30,
    pool_pre_ping=True,
    connect_args={"check_same_thread": False},  # Важно для SQLite
)

AsyncSessionLocal = async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
)


@asynccontextmanager
async def get_async_session() -> AsyncIterator[AsyncSession]:
    """
    Асинхронный контекстный менеджер для сессий БД.

    Usage:
        async with get_async_session() as session:
            result = await session.execute(query)
            # НЕ делаем session.commit() здесь!
    """
    session: AsyncSession = AsyncSessionLocal()
    try:
        yield session
        # УБИРАЕМ авто-коммит - пусть репозиторий управляет транзакциями
    except SQLAlchemyError as exc:
        logger.error(f"Database error in session: {exc}")
        await session.rollback()
        raise
    except Exception as exc:
        logger.error(f"Unexpected error in session: {exc}")
        await session.rollback()
        raise
    finally:
        await session.close()


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """Адаптер для FastAPI Dependency Injection"""
    async with get_async_session() as session:
        yield session

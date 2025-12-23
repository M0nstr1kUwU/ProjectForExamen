from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from config import settings


class AsyncDatabaseSessionManager:
    def __init__(self, db_url: str, **engine_kwargs):
        self.engine = create_async_engine(
            db_url,
            **engine_kwargs,
        )
        self.async_session_factory = async_sessionmaker(
            bind=self.engine,
            class_=AsyncSession,
            expire_on_commit=False,
            autoflush=False,
            autocommit=False,
        )

    @asynccontextmanager
    async def session(self) -> AsyncGenerator[AsyncSession, None]:
        """Асинхронный контекстный менеджер для автоматического управления сессиями"""
        session = self.async_session_factory()
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

    async def shutdown(self):
        await self.engine.dispose()


session_manager = AsyncDatabaseSessionManager(settings.db.url)

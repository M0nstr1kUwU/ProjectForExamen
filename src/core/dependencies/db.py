from typing import AsyncGenerator, Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from core.services import ServicesContainer
from db.async_session_manager import session_manager


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Dependency для получения сессии БД.
    Автоматически создает сессию, коммитит изменения и закрывает сессию.
    """
    async with session_manager.session() as session:
        yield session


async def get_services(
    session: AsyncSession = Depends(get_db_session),
) -> ServicesContainer:
    """
    Зависимость для получения контейнера сервисов.

    Автоматически создаёт ServiceContainer, используя асинхронную
    сессию SQLAlchemy, предоставленную через db_helper.

    Args:
        session (AsyncSession): Асинхронная сессия SQLAlchemy,
            внедряемая через Depends.

    Returns:
        ServicesContainer: Контейнер с сервисами (AdminService, UserService).
    """
    return ServicesContainer(session)


ServiceDep = Annotated[ServicesContainer, Depends(get_services)]

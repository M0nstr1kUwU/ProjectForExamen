from sqlalchemy.ext.asyncio import AsyncSession


class BaseRepository:
    """
    Базовый класс репозитория.

    Инкапсулирует асинхронную сессию SQLAlchemy и предоставляет её
    наследникам для выполнения операций с базой данных.
    """

    def __init__(self, session: AsyncSession):
        """
        Инициализация репозитория.

        Args:
            session (AsyncSession): Асинхронная сессия SQLAlchemy для работы с БД.
        """
        self.session: AsyncSession = session

from sqlalchemy.ext.asyncio import AsyncSession

from .admins import AdminService
from .requests import RequestService
from .users import UserService

from db.repositories import (
    UsersRepository,
    AdminsRepository,
    RequestsRepository,
)


class ServicesContainer:
    """
    Контейнер сервисов приложения.

    Инкапсулирует создание сервисов и связывает их с репозиториями,
    используя общий экземпляр `AsyncSession`.

    Атрибуты:
        admin_service (AdminService): Сервис для работы с администраторами.
        user_service (UserService): Сервис для работы с пользователями.
    """

    def __init__(self, session: AsyncSession):
        """
        Инициализация контейнера сервисов.

        Args:
            session (AsyncSession): Асинхронная сессия SQLAlchemy для работы с БД.
        """
        self.request_service = RequestService(RequestsRepository(session))
        self.admin_service = AdminService(AdminsRepository(session))
        self.user_service = UserService(UsersRepository(session))

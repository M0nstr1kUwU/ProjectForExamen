from db.exceptions import AdminNotFound
from core.schemas import BaseCreateAdminDTO, BaseOutputAdminDTO, AdminDTO
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from db.repositories import AdminsRepository


class AdminService[C: BaseCreateAdminDTO, O: BaseOutputAdminDTO]:
    """
    Сервис для работы с администраторами.

    Обеспечивает бизнес-логику поверх репозитория `AdminsRepository`:
    создание, обновление, получение, удаление и проверку существования администраторов.
    Использует DTO для валидации и возврата данных.
    """

    def __init__(self, repository: "AdminsRepository"):
        """
        Инициализация сервиса.

        Args:
            repository (AdminsRepository): Репозиторий для работы с администраторами.
        """
        self.repository = repository

    async def create_admin(self, dto: C) -> O:
        """
        Создать нового администратора.

        Args:
            dto (BaseCreateAdminDTO): DTO с данными для создания администратора.

        Returns:
            BaseOutputAdminDTO: DTO с данными созданного администратора.
        """
        orm = await self.repository.create_admin(dto)
        return AdminDTO.model_validate(orm)

    async def update_admin(self, admin_id: int, **kwargs) -> O:
        """
        Обновить данные администратора.

        Args:
            admin_id (int): Идентификатор администратора.
            **kwargs: Поля для обновления.

        Returns:
            BaseOutputAdminDTO: DTO с обновлёнными данными администратора.
        """
        admin = await self.repository.update_admin_attributes(admin_id, **kwargs)
        return AdminDTO.model_validate(admin)

    async def get_admin(self, admin_id: int) -> O | None:
        """
        Получить администратора по идентификатору.

        Args:
            admin_id (int): Идентификатор администратора.

        Returns:
            BaseOutputAdminDTO | None: DTO администратора или None, если не найден.
        """
        try:
            admin = await self.repository.get_admin(admin_id)
        except AdminNotFound(admin_id):
            return None

        return AdminDTO.model_validate(admin)

    async def get_admin_by_username(self, username: str) -> O | None:
        """
        Получить администратора по имени.

        Args:
            username (str): Имя администратора.

        Returns:
            BaseOutputAdminDTO | None: DTO администратора или None, если не найден.
        """
        try:
            admin = await self.repository.get_admin_by_username(username)
        except AdminNotFound(username):
            return None

        return AdminDTO.model_validate(admin)

    async def get_admins(self) -> list[O]:
        """
        Получить список всех администраторов.

        Returns:
            list[BaseOutputAdminDTO]: Список DTO администраторов.
        """
        return [
            AdminDTO.model_validate(admin)
            for admin in await self.repository.get_admins()
        ]

    async def admin_exists(self, admin_id: int) -> bool:
        """
        Проверить существование администратора по идентификатору.

        Args:
            admin_id (int): Идентификатор администратора.

        Returns:
            bool: True, если администратор существует, иначе False.
        """
        return await self.repository.admin_exists(admin_id)

    async def delete_admin(self, admin_id: int) -> None:
        """
        Удалить администратора по его идентификатору.

        Args:
            admin_id (int): Идентификатор администратора.

        Returns:
            None: Метод не возвращает значения, выполняет удаление
            через репозиторий.
        """
        return await self.repository.delete_admin(admin_id)

    async def admin_exists_by_username(self, username: str) -> bool:
        """
        Проверить существование администратора по идентификатору.

        Args:
            username (str): Имя администратора.

        Returns:
            bool: True, если администратор существует, иначе False.
        """
        return await self.repository.admin_exists_by_username(username)

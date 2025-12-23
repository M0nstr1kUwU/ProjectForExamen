from db.exceptions import UserNotFound
from core.schemas import BaseCreateUserDTO, BaseOutputUserDTO, UserDTO
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from db.repositories import UsersRepository


class UserService[C: BaseCreateUserDTO, O: BaseOutputUserDTO]:
    """
    Сервис для работы с пользователями.

    Инкапсулирует бизнес-логику поверх репозитория `UsersRepository`:
    создание, обновление, получение, удаление и проверку существования пользователей.
    Использует DTO для валидации и возврата данных.
    """

    def __init__(self, repository: "UsersRepository"):
        """
        Инициализация сервиса.

        Args:
            repository (UsersRepository): Репозиторий для работы с пользователями.
        """
        self.repository = repository

    async def create_user(self, dto: C) -> O:
        """
        Создать нового пользователя.

        Args:
            dto (BaseCreateUserDTO): DTO с данными для создания пользователя.

        Returns:
            BaseOutputUserDTO: DTO с данными созданного пользователя.
        """

        orm = await self.repository.create_user(dto)
        return UserDTO.model_validate(orm)

    async def update_user(self, user_id: int, **kwargs) -> O:
        """
        Обновить данные пользователя.

        Args:
            user_id (int): Идентификатор пользователя.
            **kwargs: Поля для обновления.

        Returns:
            BaseOutputUserDTO: DTO с обновлёнными данными пользователя.
        """
        user = await self.repository.update_user_attributes(user_id, **kwargs)
        return UserDTO.model_validate(user)

    async def get_user(self, user_id: int) -> O | None:
        """
        Получить пользователя по идентификатору.

        Args:
            user_id (int): Идентификатор пользователя.

        Returns:
            BaseOutputUserDTO | None: DTO пользователя или None, если не найден.
        """
        try:
            user = await self.repository.get_user(user_id)
        except UserNotFound:
            return None
        return UserDTO.model_validate(user)

    async def get_user_by_username(self, username: str) -> O | None:
        """
        Получить пользователя по имени.

        Args:
            username (str): Имя пользователя.

        Returns:
            BaseOutputUserDTO | None: DTO пользователя или None, если не найден.
        """
        try:
            user = await self.repository.get_user_by_username(username)
        except UserNotFound:
            return None
        return UserDTO.model_validate(user)

    async def get_users(self) -> list[O]:
        """
        Получить список всех пользователей.

        Returns:
            list[BaseOutputUserDTO]: Список DTO пользователей.
        """
        return [
            UserDTO.model_validate(user) for user in await self.repository.get_users()
        ]

    async def user_exists(self, user_id: int) -> bool:
        """
        Проверить существование пользователя по ID.

        Args:
            user_id (int): Идентификатор пользователя.

        Returns:
            bool: True, если пользователь существует, иначе False.
        """
        return await self.repository.user_exists(user_id)

    async def user_exists_by_username(self, username: str) -> bool:
        """
        Проверить существование пользователя по ID.

        Args:
            username (str): Имя пользователя.

        Returns:
            bool: True, если пользователь существует, иначе False.
        """
        return await self.repository.user_exists_by_username(username)

from sqlalchemy import exists
from sqlalchemy.engine import Result
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload

from db.exceptions import UserNotFound
from db.models import UserORM
from core.schemas import BaseCreateUserDTO
from .base_repository import BaseRepository


class UsersRepository[T: BaseCreateUserDTO](BaseRepository):
    """
    Репозиторий для работы с пользователями.

    Инкапсулирует операции CRUD для сущности UserORM
    и отделяет бизнес-логику от взаимодействия с базой данных.
    """

    async def create_user(self, user: T) -> UserORM:
        """
        Создать нового пользователя.

        Args:
            user (BaseCreateUserDTO): DTO с данными для создания пользователя.

        Returns:
            UserORM: ORM-объект созданного пользователя.
        """

        user = UserORM(**user.model_dump())
        self.session.add(user)
        await self.session.commit()
        return await self.get_user(user.id)

    async def get_users(self) -> list[UserORM]:
        """
        Получить список всех пользователей, отсортированных по ID.

        Returns:
            list[UserORM]: Список ORM-объектов пользователей.
        """
        stmt = (
            select(UserORM).options(selectinload(UserORM.requests)).order_by(UserORM.id)
        )
        result: Result = await self.session.execute(stmt)
        return list(result.scalars())

    async def get_user(self, user_id: int) -> UserORM:
        """
        Получить пользователя по ID.

        Args:
            user_id (int): Идентификатор пользователя.

        Raises:
            UserNotFound: Если пользователь с указанным ID не найден.

        Returns:
            UserORM: ORM-объект пользователя.
        """
        stmt = (
            select(UserORM)
            .options(selectinload(UserORM.requests))
            .where(UserORM.id == user_id)
        )
        result: Result = await self.session.execute(stmt)
        result_orm: UserORM = result.scalar_one_or_none()
        if not result_orm:
            raise UserNotFound(user_id)
        return result_orm

    async def get_user_by_username(self, username: str) -> UserORM:
        """
        Получить пользователя по имени.

        Args:
            username (str): Имя пользователя.

        Raises:
            UserNotFound: Если пользователь с указанным именем не найден.

        Returns:
            UserORM: ORM-объект пользователя.
        """
        stmt = (
            select(UserORM)
            .options(selectinload(UserORM.requests))
            .where(UserORM.username == username)
        )
        result: Result = await self.session.execute(stmt)
        result_orm: UserORM = result.scalar_one_or_none()
        if not result_orm:
            raise UserNotFound(username)
        return result_orm

    async def update_user_attributes(self, user_id: int, **attributes) -> UserORM:
        """
        Обновить атрибуты пользователя.

        Args:
            user_id (int): Идентификатор пользователя.
            **attributes: Словарь атрибутов для обновления.

        Returns:
            UserORM: ORM-объект пользователя с обновлёнными данными.
        """
        user_orm = await self.get_user(user_id)
        for attr_name, attr_value in attributes.items():
            setattr(user_orm, attr_name, attr_value)
        await self.session.commit()
        return user_orm

    async def user_exists(self, user_id: int) -> bool:
        """
        Проверить существование пользователя по ID.

        Args:
            user_id (int): Идентификатор пользователя.

        Returns:
            bool: True, если пользователь существует, иначе False.
        """
        stmt = select(exists().where(UserORM.id == user_id))
        result = await self.session.execute(stmt)
        return result.scalar()

    async def user_exists_by_username(self, username: str) -> bool:
        """
        Проверить существование пользователя по ID.

        Args:
            username (str): Имя пользователя.

        Returns:
            bool: True, если пользователь существует, иначе False.
        """
        stmt = select(exists().where(UserORM.username == username))
        result = await self.session.execute(stmt)
        return result.scalar()

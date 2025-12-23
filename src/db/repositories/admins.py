from sqlalchemy import exists
from sqlalchemy.engine import Result
from sqlalchemy.future import select

from db.exceptions import AdminNotFound
from db.models import AdminORM
from core.schemas import BaseCreateAdminDTO
from .base_repository import BaseRepository


class AdminsRepository[T: BaseCreateAdminDTO](BaseRepository):
    """
    Репозиторий для работы с администраторами.

    Инкапсулирует операции CRUD для сущности AdminORM
    и отделяет бизнес-логику от взаимодействия с базой данных.
    """

    async def create_admin(self, admin: T) -> AdminORM:
        """
        Создать нового администратора.

        Args:
            admin (BaseCreateAdminDTO): DTO с данными для создания администратора.

        Returns:
            AdminORM: ORM-объект созданного администратора.
        """
        admin = AdminORM(**admin.model_dump())
        self.session.add(admin)
        await self.session.commit()
        return await self.get_admin(admin.id)

    async def get_admins(self) -> list[AdminORM]:
        """
        Получить список всех администраторов.

        Returns:
            list[AdminORM]: Список ORM-объектов администраторов.
        """
        stmt = select(AdminORM).order_by(AdminORM.id)
        result: Result = await self.session.execute(stmt)
        return list(result.scalars())

    async def get_admin(self, admin_id: int) -> AdminORM:
        """
        Получить администратора по ID.

        Args:
            admin_id (int): Идентификатор администратора.

        Raises:
            AdminNotFound: Если администратор с указанным ID не найден.

        Returns:
            AdminORM: ORM-объект администратора.
        """
        stmt = select(AdminORM).where(AdminORM.id == admin_id)
        result: Result = await self.session.execute(stmt)
        result_orm: AdminORM = result.scalar_one_or_none()
        if not result_orm:
            raise AdminNotFound(admin_id)
        return result_orm

    async def get_admin_by_username(self, username: str) -> AdminORM:
        """
        Получить администратора по имени пользователя.

        Args:
            username (str): Имя пользователя администратора.

        Raises:
            AdminNotFound: Если администратор с указанным именем не найден.

        Returns:
            AdminORM: ORM-объект администратора.
        """
        stmt = select(AdminORM).where(AdminORM.username == username)
        result: Result = await self.session.execute(stmt)
        result_orm: AdminORM = result.scalar_one_or_none()
        if not result_orm:
            raise AdminNotFound(username)
        return result_orm

    async def update_admin_attributes(self, admin_id: int, **attributes) -> AdminORM:
        """
        Обновить атрибуты администратора.

        Args:
            admin_id (int): Идентификатор администратора.
            **attributes: Словарь атрибутов для обновления.

        Returns:
            AdminORM: ORM-объект администратора с обновлёнными данными.
        """
        admin_orm = await self.get_admin(admin_id)
        for attr_name, attr_value in attributes.items():
            setattr(admin_orm, attr_name, attr_value)
        await self.session.commit()
        return admin_orm

    async def delete_admin(self, admin_id: int) -> None:
        """
        Удалить администратора по его идентификатору.

        Args:
            admin_id (int): Идентификатор администратора.

        Returns:
            None: Метод не возвращает значения, выполняет удаление
            и фиксирует изменения в базе данных.
        """
        admin_orm = await self.get_admin(admin_id)

        await self.session.delete(admin_orm)
        await self.session.commit()

    async def admin_exists(self, admin_id: int) -> bool:
        """
        Проверить существование администратора по ID.

        Args:
            admin_id (int): Идентификатор администратора.

        Returns:
            bool: True, если администратор существует, иначе False.
        """
        stmt = select(exists().where(AdminORM.id == admin_id))
        result = await self.session.execute(stmt)
        return result.scalar()

    async def admin_exists_by_username(self, username: str) -> bool:
        """
        Проверить существование администратора по ID.

        Args:
            username (str): Имя администратора.

        Returns:
            bool: True, если администратор существует, иначе False.
        """
        stmt = select(exists().where(AdminORM.username == username))
        result = await self.session.execute(stmt)
        return result.scalar()

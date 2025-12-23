from sqlalchemy import exists
from sqlalchemy.engine import Result
from sqlalchemy.future import select

from db.exceptions import RequestNotFound
from db.models import RequestORM
from core.schemas import BaseCreateRequestDTO
from .base_repository import BaseRepository


class RequestsRepository[T: BaseCreateRequestDTO](BaseRepository):
    """
    Репозиторий для работы с заявкими.

    Инкапсулирует операции CRUD для сущности RequestORM
    и отделяет бизнес-логику от взаимодействия с базой данных.
    """

    async def create_request(self, request: T) -> RequestORM:
        """
        Создать нового заявки.

        Args:
            request (BaseCreateRequestDTO): DTO с данными для создания заявки.

        Returns:
            RequestORM: ORM-объект созданного заявки.
        """
        request = RequestORM(**request.model_dump())
        self.session.add(request)
        await self.session.commit()
        return await self.get_request(request.id)

    async def get_requests(self) -> list[RequestORM]:
        """
        Получить список всех заявок, отсортированных по ID.

        Returns:
            list[RequestORM]: Список ORM-объектов заявок.
        """
        stmt = select(RequestORM).order_by(RequestORM.id)
        result: Result = await self.session.execute(stmt)
        return list(result.scalars())

    async def get_request(self, request_id: int) -> RequestORM:
        """
        Получить заявку по ID.

        Args:
            request_id (int): Идентификатор заявки.

        Raises:
            RequestNotFound: Если заявка с указанным ID не найдена.

        Returns:
            RequestORM: ORM-объект заявки.
        """
        stmt = select(RequestORM).where(RequestORM.id == request_id)
        result: Result = await self.session.execute(stmt)
        result_orm: RequestORM = result.scalar_one_or_none()
        if not result_orm:
            raise RequestNotFound(request_id)
        return result_orm

    async def update_request_attributes(
        self, request_id: int, **attributes
    ) -> RequestORM:
        """
        Обновить атрибуты  заявки.

        Args:
            request_id (int): Идентификатор  заявки.
            **attributes: Словарь атрибутов для обновления.

        Returns:
            RequestORM: ORM-объект заявки с обновлёнными данными.
        """
        request_orm = await self.get_request(request_id)
        for attr_name, attr_value in attributes.items():
            setattr(request_orm, attr_name, attr_value)
        await self.session.commit()
        return request_orm

    async def delete_request(self, request_id: int) -> None:
        """
        Удалить заявку по его идентификатору.

        Args:
            request_id (int): Идентификатор запроса.

        Returns:
            None: Метод не возвращает значения, выполняет удаление
            и фиксирует изменения в базе данных.
        """
        request_orm = await self.get_request(request_id)

        await self.session.delete(request_orm)
        await self.session.commit()

    async def request_exists(self, request_id: int) -> bool:
        """
        Проверить существование заявки по ID.

        Args:
            request_id (int): Идентификатор заявки.

        Returns:
            bool: True, если заявка существует, иначе False.
        """
        stmt = select(exists().where(RequestORM.id == request_id))
        result = await self.session.execute(stmt)
        return result.scalar()

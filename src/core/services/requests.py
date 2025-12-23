from db.exceptions import RequestNotFound
from core.schemas import BaseCreateRequestDTO, BaseOutputRequestDTO, RequestDTO
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from db.repositories import RequestsRepository


class RequestService[C: BaseCreateRequestDTO, O: BaseOutputRequestDTO]:
    """
    Сервис для работы с заявкими.

    Обеспечивает бизнес-логику поверх репозитория `RequestsRepository`:
    создание, обновление, получение, удаление и проверку существования заявок.
    Использует DTO для валидации и возврата данных.
    """

    def __init__(self, repository: "RequestsRepository"):
        """
        Инициализация сервиса.

        Args:
            repository (RequestsRepository): Репозиторий для работы с заявкими.
        """
        self.repository = repository

    async def create_request(self, dto: C) -> O:
        """
        Создать нового заявки.

        Args:
            dto (BaseCreateRequestDTO): DTO с данными для создания заявки.

        Returns:
            BaseOutputRequestDTO: DTO с данными созданного заявки.
        """
        orm = await self.repository.create_request(dto)
        return RequestDTO.model_validate(orm)

    async def update_request(self, request_id: int, **kwargs) -> O:
        """
        Обновить данные заявки.

        Args:
            request_id (int): Идентификатор заявки.
            **kwargs: Поля для обновления.

        Returns:
            BaseOutputRequestDTO: DTO с обновлёнными данными заявки.
        """
        request = await self.repository.update_request_attributes(request_id, **kwargs)
        return RequestDTO.model_validate(request)

    async def get_request(self, request_id: int) -> O | None:
        """
        Получить заявки по идентификатору.

        Args:
            request_id (int): Идентификатор заявки.

        Returns:
            BaseOutputRequestDTO | None: DTO заявки или None, если не найден.
        """
        try:
            request = await self.repository.get_request(request_id)
        except RequestNotFound(request_id):
            return None

        return RequestDTO.model_validate(request)

    async def get_requests(self) -> list[O]:
        """
        Получить список всех заявок.

        Returns:
            list[BaseOutputRequestDTO]: Список DTO заявок.
        """
        return [
            RequestDTO.model_validate(request)
            for request in await self.repository.get_requests()
        ]

    async def delete_request(self, request_id: int) -> None:
        """
        Удалить запрос по его идентификатору.

        Args:
            request_id (int): Идентификатор запроса.

        Returns:
            None: Метод не возвращает значения, выполняет удаление
            через репозиторий.
        """
        return await self.repository.delete_request(request_id)

    async def request_exists(self, request_id: int) -> bool:
        """
        Проверить существование заявки по идентификатору.

        Args:
            request_id (int): Идентификатор заявки.

        Returns:
            bool: True, если заявка существует, иначе False.
        """
        return await self.repository.request_exists(request_id)

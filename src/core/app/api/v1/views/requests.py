from fastapi import APIRouter

from core.dependencies import ServiceDep

from core.schemas import RequestDTO, CreateRequestDTO


router = APIRouter(tags=["requests"])


@router.get("/", response_model=list[RequestDTO])
async def get_requests(
    services: ServiceDep,
):
    """
    Получить список всех запросов.

    Args:
        services (ServiceDep): Зависимости сервиса, предоставляющие доступ к request_service.

    Returns:
        list[RequestDTO]: Список объектов запросов.
    """
    return await services.request_service.get_requests()


@router.get("/{request_id}/", response_model=RequestDTO | None)
async def get_request(
    request_id: int,
    services: ServiceDep,
):
    """
    Получить запрос по его идентификатору.

    Args:
        request_id (int): Идентификатор запроса.
        services (ServiceDep): Зависимости сервиса.

    Returns:
        RequestDTO | None: Объект запроса, если найден, иначе None.
    """
    return await services.request_service.get_request(request_id)


@router.post("/", response_model=RequestDTO)
async def create_request(
    request: CreateRequestDTO,
    services: ServiceDep,
):
    """
    Создать новый запрос.

    Args:
        request (CreateRequestDTO): Данные для создания запроса.
        services (ServiceDep): Зависимости сервиса.

    Returns:
        RequestDTO: Созданный объект запроса.
    """
    return await services.request_service.create_request(request)


@router.delete("/{request_id}/", response_model=None)
async def delete_request(
    request_id: int,
    services: ServiceDep,
):
    """
    Удалить запрос по его идентификатору.

    Args:
        request_id (int): Идентификатор запроса.
        services (ServiceDep): Зависимости сервиса.

    Returns:
        None: Метод не возвращает значения, выполняет удаление.
    """
    return await services.request_service.delete_request(request_id)

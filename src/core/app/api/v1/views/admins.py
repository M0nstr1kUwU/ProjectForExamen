from fastapi import APIRouter

from core.exceptions import AdminAlreadyExists
from core.utils import hash_password
from core.dependencies import ServiceDep
from core.schemas import AdminDTO, CreateAdminDTO

router = APIRouter(tags=["admins"])


@router.get("/", response_model=list[AdminDTO])
async def get_admins(services: ServiceDep):
    """
    Получить список всех администраторов.

    Args:
        services (ServiceDep): Зависимости сервиса, предоставляющие доступ к admin_service.

    Returns:
        list[AdminDTO]: Список объектов администраторов.
    """
    return await services.admin_service.get_admins()


@router.get("/id/{admin_id}/", response_model=AdminDTO | None)
async def get_admin(admin_id: int, services: ServiceDep):
    """
    Получить администратора по его идентификатору.

    Args:
        admin_id (int): Идентификатор администратора.
        services (ServiceDep): Зависимости сервиса.

    Returns:
        AdminDTO | None: Объект администратора, если найден, иначе None.
    """
    return await services.admin_service.get_admin(admin_id)


@router.get("/username/{username}/", response_model=AdminDTO | None)
async def get_admin_by_username(username: str, services: ServiceDep):
    """
    Получить администратора по имени пользователя.

    Args:
        username (str): Имя пользователя администратора.
        services (ServiceDep): Зависимости сервиса.

    Returns:
        AdminDTO | None: Объект администратора, если найден, иначе None.
    """
    return await services.admin_service.get_admin_by_username(username)


@router.post("/", response_model=AdminDTO)
async def create_admin(
    admin: CreateAdminDTO,
    services: ServiceDep,
):
    """
    Создать нового администратора.

    Args:
        admin (CreateAdminDTO): Данные для создания администратора.
        services (ServiceDep): Зависимости сервиса.

    Returns:
        AdminDTO: Созданный объект администратора.

    Raises:
        AdminAlreadyExists: Если администратор с таким username уже существует.
    """
    if not await services.admin_service.admin_exists_by_username(admin.username):
        admin.password = hash_password(admin.password)
        return await services.admin_service.create_admin(admin)
    raise AdminAlreadyExists


@router.delete("/id/{admin_id}/", response_model=None)
async def delete_admin(
    admin_id: int,
    services: ServiceDep,
):
    """
    Удалить администратора по его идентификатору.

    Args:
        admin_id (int): Идентификатор администратора.
        services (ServiceDep): Зависимости сервиса.

    Returns:
        None: Метод не возвращает значения, выполняет удаление.
    """
    return await services.admin_service.delete_admin(admin_id)

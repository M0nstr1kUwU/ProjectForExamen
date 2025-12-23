from fastapi import APIRouter, Depends

from core.exceptions import UserAlreadyExists
from core.utils import hash_password
from core.dependencies import ServiceDep

from core.schemas import UserDTO, CreateUserDTO

router = APIRouter(tags=["users"])


@router.get("/", response_model=list[UserDTO])
async def get_users(
    services: ServiceDep,
):
    """
    Получить список всех пользователей.

    Args:
        services (ServiceDep): Зависимости сервиса, предоставляющие доступ к user_service.

    Returns:
        list[UserDTO]: Список объектов пользователей.
    """
    return await services.user_service.get_users()


@router.get("/id/{user_id}/", response_model=UserDTO | None)
async def get_user(
    user_id: int,
    services: ServiceDep,
):
    """
    Получить пользователя по его идентификатору.

    Args:
        user_id (int): Идентификатор пользователя.
        services (ServiceDep): Зависимости сервиса.

    Returns:
        UserDTO | None: Объект пользователя, если найден, иначе None.
    """
    return await services.user_service.get_user(user_id)


@router.get("/username/{username}/", response_model=UserDTO | None)
async def get_user_by_username(
    username: str,
    services: ServiceDep,
):
    """
    Получить пользователя по имени пользователя.

    Args:
        username (str): Имя пользователя.
        services (ServiceDep): Зависимости сервиса.

    Returns:
        UserDTO | None: Объект пользователя, если найден, иначе None.
    """
    return await services.user_service.get_user_by_username(username)


@router.post("/", response_model=UserDTO)
async def create_user(
    user: CreateUserDTO,
    services: ServiceDep,
):
    """
    Создать нового пользователя.

    Args:
        user (CreateUserDTO): Данные для создания пользователя.
        services (ServiceDep): Зависимости сервиса.

    Returns:
        UserDTO: Созданный объект пользователя.

    Raises:
        UserAlreadyExists: Если пользователь с таким username уже существует.
    """
    if not await services.user_service.user_exists_by_username(user.username):
        user.password = hash_password(user.password)
        return await services.user_service.create_user(user)
    raise UserAlreadyExists

from fastapi import APIRouter, Depends

from core.dependencies import ServiceDep
from core.exceptions import UserAlreadyExists
from core.schemas import TokenInfo, UserDTO, CreateUserDTO
from core.utils import encode_jwt, hash_password
from core.dependencies import get_current_active_auth_user, validate_auth_user

router = APIRouter(tags=["auth"])


@router.post("/register", response_model=UserDTO)
async def register(
    user: CreateUserDTO,
    services: ServiceDep,
):
    """
    Зарегистрировать нового пользователя.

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


@router.post("/login", response_model=TokenInfo)
async def login(
    user: UserDTO = Depends(validate_auth_user),
):
    """
    Авторизация пользователя и получение JWT‑токена.

    Args:
        user (UserDTO): Объект пользователя, прошедший валидацию.

    Returns:
        TokenInfo: Информация о токене доступа (JWT).
    """
    payload = {
        "sub": user.username,
        "username": user.username,
        "email": user.email,
    }
    token = encode_jwt(payload)
    return TokenInfo(access_token=token, token_type="Bearer")


@router.get("/me")
async def auth_user_check_self_info(
    user: UserDTO = Depends(get_current_active_auth_user),
):
    """
    Получить информацию о текущем аутентифицированном пользователе.

    Args:
        user (UserDTO): Текущий активный пользователь.

    Returns:
        dict: Словарь с данными пользователя (username и email).
    """
    return {"username": user.username, "email": user.email}

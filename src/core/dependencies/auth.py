from fastapi import Form, Depends
from fastapi.security import OAuth2PasswordBearer

# from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jwt import InvalidTokenError

from core.utils import verify_password, decode_jwt
from .db import get_services
from core.exceptions import UnauthedException, InactiveUser, InvalidToken
from core.schemas import UserDTO
from core.services import ServicesContainer

# http_bearer = HTTPBearer()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login/")


async def validate_auth_user(
    username: str = Form(),
    password: str = Form(),
    services: ServicesContainer = Depends(get_services),
) -> UserDTO:
    """
    Проверить учетные данные пользователя при аутентификации.

    Args:
        username (str): Имя пользователя.
        password (str): Пароль пользователя.
        services (ServicesContainer): Контейнер сервисов для доступа к user_service.

    Returns:
        UserDTO: Объект пользователя, если проверка прошла успешно.

    Raises:
        UnauthedException: Если пользователь не найден или пароль неверный.
        InactiveUser: Если учетная запись пользователя неактивна.
    """
    if not (user := await services.user_service.get_user_by_username(username)):
        raise UnauthedException

    if not verify_password(password, user.password):
        raise UnauthedException

    if not user.active:
        raise InactiveUser
    return user


async def get_current_token_payload(
    token: str = Depends(oauth2_scheme),
) -> dict:
    """
    Получить полезную нагрузку (payload) из JWT‑токена.

    Args:
        token (str): JWT‑токен, полученный через OAuth2 схему.

    Returns:
        dict: Раскодированная полезная нагрузка токена.

    Raises:
        InvalidToken: Если токен недействителен или не может быть декодирован.
    """
    try:
        payload = decode_jwt(token=token)
    except InvalidTokenError:
        raise InvalidToken
    return payload


async def get_current_auth_user(
    payload: dict = Depends(get_current_token_payload),
    services: ServicesContainer = Depends(get_services),
) -> UserDTO:
    """
    Получить текущего аутентифицированного пользователя по данным токена.

    Args:
        payload (dict): Полезная нагрузка JWT‑токена.
        services (ServicesContainer): Контейнер сервисов для доступа к user_service.

    Returns:
        UserDTO: Объект пользователя, если найден.

    Raises:
        InvalidToken: Если пользователь не найден по данным токена.
    """
    username: str | None = payload.get("sub")
    if user := await services.user_service.get_user_by_username(username):
        return user
    raise InvalidToken


async def get_current_active_auth_user(
    user: UserDTO = Depends(get_current_auth_user),
) -> UserDTO:
    """
    Проверить, что текущий аутентифицированный пользователь активен.

    Args:
        user (UserDTO): Объект пользователя, полученный из токена.

    Returns:
        UserDTO: Активный пользователь.

    Raises:
        InactiveUser: Если учетная запись пользователя неактивна.
    """
    if user.active:
        return user
    raise InactiveUser

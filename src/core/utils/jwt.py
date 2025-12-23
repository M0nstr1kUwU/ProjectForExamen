from datetime import datetime, timezone, timedelta

from jwt import encode as jwt_encode, decode as jwt_decode

from config import settings


def encode_jwt(
    payload: dict,
    key: str = settings.auth_jwt.private_key_path.read_text(),
    algorithm: str = settings.auth_jwt.algorithm,
    expire_minutes: int = settings.auth_jwt.access_token_expire_minutes,
    expire_timedelta: timedelta | None = None,
):
    """
    Сформировать JWT‑токен с заданной полезной нагрузкой.

    Args:
        payload (dict): Данные, которые будут закодированы в токене.
        key (str): Приватный ключ для подписи токена.
        algorithm (str): Алгоритм подписи (например, RS256).
        expire_minutes (int): Время жизни токена в минутах.
        expire_timedelta (timedelta | None): Альтернативный срок действия токена.

    Returns:
        str: Закодированный JWT‑токен.
    """
    to_encode = payload.copy()
    now = datetime.now(timezone.utc)

    if expire_timedelta:
        expire = now + expire_timedelta
    else:
        expire = now + timedelta(minutes=expire_minutes)
    to_encode.update(exp=expire, iat=now)

    encoded = jwt_encode(
        to_encode,
        key,
        algorithm=algorithm,
    )
    return encoded


def decode_jwt(
    token: str | bytes,
    key: str = settings.auth_jwt.public_key_path.read_text(),
    algorithm: str = settings.auth_jwt.algorithm,
):
    """
    Раскодировать JWT‑токен и получить полезную нагрузку.

    Args:
        token (str | bytes): JWT‑токен для декодирования.
        key (str): Публичный ключ для проверки подписи.
        algorithm (str): Алгоритм подписи (например, RS256).

    Returns:
        dict: Декодированная полезная нагрузка токена.
    """
    decoded = jwt_decode(
        token,
        key,
        algorithms=[algorithm],
    )
    return decoded

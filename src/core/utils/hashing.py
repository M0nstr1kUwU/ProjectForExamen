from argon2.exceptions import VerifyMismatchError

from config import settings


def hash_password(password: str) -> str:
    """Хэширование пароля с использованием Argon2 с автоматической солью"""
    return settings.password_hasher.hash(password)


def verify_password(password: str, hashed: str) -> bool:
    """Проверка пароля против хэша"""
    try:
        settings.password_hasher.verify(hashed, password)
        return True
    except VerifyMismatchError:
        return False

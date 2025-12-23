from pathlib import Path
from argon2 import PasswordHasher
from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict

basedir = Path(__file__).parent.parent


class DBSettings(BaseModel):
    """
    Настройки базы данных.
    Используются для конфигурации подключения к БД.
    """

    url: str = f"sqlite+aiosqlite:///{basedir}/.db.sqlite3"


class AuthJWT(BaseModel):
    """
    Настройки JWT‑аутентификации.
    Содержат пути к ключам, алгоритм подписи и время жизни токена.
    """

    private_key_path: Path = basedir / "certs" / "private.pem"
    public_key_path: Path = basedir / "certs" / "public.pem"
    algorithm: str = "RS256"
    access_token_expire_minutes: int = 15


class Settings(BaseSettings):
    """
    Конфигурация приложения.
    Значения загружаются из файла `.env` и переменных окружения.
    Содержит настройки базы данных, API и параметры хэширования паролей
    """

    model_config = SettingsConfigDict(env_file=".env", env_nested_delimiter="__")

    photos_path: Path = basedir / "uploads" / "photos"
    password_hasher: PasswordHasher = PasswordHasher(
        time_cost=3,
        memory_cost=65536,
        parallelism=4,
        hash_len=32,
    )

    db: DBSettings = DBSettings()
    auth_jwt: AuthJWT = AuthJWT()


# def load_settings(env_file: str = ".env") -> Settings:
#     return Settings(_env_file=env_file)


settings = Settings()

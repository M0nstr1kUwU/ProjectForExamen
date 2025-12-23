from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from .requests import RequestORM


class UserORM(Base):
    """
    ORM‑модель пользователя системы.

    Особенности:
    - Наследует Base и описывает таблицу пользователей.
    - Основные поля:
        * id — первичный ключ, автогенерируемый.
        * username — уникальное имя пользователя.
        * password — хэш пароля.
        * email — уникальный адрес электронной почты.
        * active — флаг активности учетной записи.
    - Связи:
        * requests — список связанных запросов (RequestORM),
          связь двусторонняя через back_populates="user",
          поддерживает каскадное удаление (all, delete-orphan).
    """

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(unique=True)
    password: Mapped[str] = mapped_column()
    email: Mapped[str] = mapped_column(unique=True)
    active: Mapped[bool] = mapped_column(default=True, server_default="true")

    requests: Mapped[list["RequestORM"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan",
    )

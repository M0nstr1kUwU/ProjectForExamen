from sqlalchemy.orm import Mapped, mapped_column

from .base import Base


class AdminORM(Base):
    """
    ORM‑модель администратора системы.

    Особенности:
    - Наследует Base и использует SQLAlchemy ORM для описания таблицы.
    - Содержит основные поля учетной записи администратора:
        * id — первичный ключ, автогенерируемый.
        * username — имя пользователя.
        * password — хэш пароля.
        * email — уникальный адрес электронной почты.
        * active — флаг активности учетной записи.
    - Таблица формируется автоматически на основе имени класса (admin → admins).
    """

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column()
    password: Mapped[str] = mapped_column()
    email: Mapped[str] = mapped_column(unique=True)
    active: Mapped[bool] = mapped_column(default=True, server_default="true")

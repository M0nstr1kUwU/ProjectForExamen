from datetime import datetime

from sqlalchemy import Column, DateTime
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.orm import DeclarativeBase, declared_attr, Mapped, mapped_column
from sqlalchemy.sql import func


class Base(AsyncAttrs, DeclarativeBase):
    """
    Базовый класс для всех ORM‑моделей.

    Особенности:
    - Наследует AsyncAttrs и DeclarativeBase для поддержки асинхронных операций.
    - Автоматически добавляет поля аудита:
        * created_at — дата и время создания записи.
        * updated_at — дата и время последнего обновления записи.
    - Автоматически формирует имя таблицы на основе имени класса:
        * Приводит имя класса к нижнему регистру.
        * Убирает суффикс 'ORM', если он есть.
        * Добавляет 's' в конце (например, UserORM → users).
    """

    created_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=func.now(),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=func.now(),
        onupdate=func.now(),
    )

    @declared_attr.directive
    def __tablename__(cls) -> str:
        """
        Автоматически генерирует имя таблицы на основе имени класса.
        """
        name = cls.__name__.lower().replace("orm", "")
        return f"{name}s"

from decimal import Decimal
from typing import TYPE_CHECKING
from datetime import datetime

from sqlalchemy import ForeignKey, Enum, DateTime, Numeric
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.constants import RequestStatus
from .base import Base

if TYPE_CHECKING:
    from .users import UserORM


class RequestORM(Base):
    """
    ORM‑модель заявки пользователя.

    Особенности:
    - Наследует Base и описывает таблицу заявок.
    - Основные поля:
        * id — первичный ключ, автогенерируемый.
        * user_id — внешний ключ на таблицу пользователей.
        * front_side_url — ссылка на изображение лицевой стороны документа.
        * back_side_url — ссылка на изображение обратной стороны документа.
        * status — текущий статус заявки (enum RequestStatus).
        * delivery_time — дата и время доставки/исполнения.
        * department — зарезервировано для добавления отделений в будущем.
        * price — стоимость заявки, хранится с точностью до двух знаков после запятой.
    - Связи:
        * user — связь с пользователем (UserORM),
          двусторонняя через back_populates="requests".
    """

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    user: Mapped["UserORM"] = relationship(back_populates="requests")

    front_side_url: Mapped[str] = mapped_column(unique=True, nullable=True)
    back_side_url: Mapped[str] = mapped_column(unique=True, nullable=True)

    status: Mapped[RequestStatus] = mapped_column(Enum(RequestStatus))
    delivery_time: Mapped[datetime] = mapped_column(DateTime(timezone=True))

    price: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=Decimal("0.00"))

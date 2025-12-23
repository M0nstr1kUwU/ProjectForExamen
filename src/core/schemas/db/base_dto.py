from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from constants import RequestStatus


class BaseDTO(BaseModel):
    """
    Базовый класс для всех DTO.
    Использует Pydantic BaseModel и позволяет создавать объекты из атрибутов ORM.
    """

    model_config = ConfigDict(from_attributes=True)


class BaseUserDTO(BaseDTO):
    """
    Базовый DTO для пользователя.
    """

    username: str = Field(min_length=3, max_length=20)
    password: str = Field(min_length=8, max_length=120)
    email: EmailStr


class BaseAdminDTO(BaseDTO):
    """
    Базовый DTO для пользователя.
    """

    username: str = Field(min_length=3, max_length=20)
    password: str = Field(min_length=8, max_length=120)
    email: EmailStr


class BaseRequestDTO(BaseDTO):
    """
    Базовый DTO для заявок.
    """

    user_id: int

    front_side_url: str
    back_side_url: str

    status: RequestStatus
    delivery_time: datetime

    price: Decimal = Field(default=Decimal("0.00"))

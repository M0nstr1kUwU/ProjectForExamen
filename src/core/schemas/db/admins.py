from pydantic import Field

from .base_dto import BaseAdminDTO


class BaseCreateAdminDTO(BaseAdminDTO):
    """
    DTO для создания администратора.
    Помимо стандартного пароля хранит хэшированный пароль.
    """


class BaseOutputAdminDTO(BaseAdminDTO):
    """
    DTO для вывода информации об администраторе.
    Наследует базовые поля пользователя.
    """

    id: int
    active: bool = True


class AdminDTO(BaseOutputAdminDTO):
    """
    Полный DTO администратора.
    Используется для возврата данных об администраторе.
    """

    pass


class CreateAdminDTO(BaseCreateAdminDTO):
    """
    DTO для запроса на создание администратора.
    """

    pass

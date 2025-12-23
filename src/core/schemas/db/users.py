from .base_dto import BaseUserDTO

from .requests import RequestDTO


class BaseCreateUserDTO(BaseUserDTO):
    """
    DTO для создания пользователя.
    """


class BaseOutputUserDTO(BaseUserDTO):
    """
    DTO для вывода информации о пользователе.
    """

    id: int
    requests: list["RequestDTO"] = []
    active: bool = True


class UserDTO(BaseOutputUserDTO):
    """
    Полный DTO пользователя.
    Используется для возврата данных о пользователе.
    """

    pass


class CreateUserDTO(BaseCreateUserDTO):
    """
    DTO для запроса на создание пользователя.
    """

    pass

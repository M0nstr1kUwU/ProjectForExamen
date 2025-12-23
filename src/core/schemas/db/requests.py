from .base_dto import BaseRequestDTO


class BaseCreateRequestDTO(BaseRequestDTO):
    """
    DTO для создания заявок.
    """

    pass


class BaseOutputRequestDTO(BaseRequestDTO):
    """
    DTO для вывода информации о заявке.
    """

    id: int


class RequestDTO(BaseOutputRequestDTO):
    """
    Полный DTO заявки.
    Используется для возврата данных о завявке.
    """

    pass


class CreateRequestDTO(BaseCreateRequestDTO):
    """
    DTO для запроса на создание заявки.
    """

    pass

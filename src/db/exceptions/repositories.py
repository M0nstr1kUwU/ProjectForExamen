class ObjNotFound(Exception):
    """
    Базовое исключение для случаев, когда объект не найден.

    Формирует сообщение в зависимости от типа переданного идентификатора:
    - int → используется как obj_id
    - str → используется как name
    """

    def __init__(self, obj_info: int | str):
        obj_name = self.__class__.__name__.replace("NotFound", "")
        super().__init__(
            f"{obj_name} with "
            f"{'obj_id' if isinstance(obj_info, int) else 'name'} {obj_info} "
            f"not found"
        )


class UserNotFound(ObjNotFound):
    """Исключение для случая, когда пользователь не найден"""

    pass


class AdminNotFound(ObjNotFound):
    """Исключение для случая, когда администратор не найден"""

    pass


class RequestNotFound(ObjNotFound):
    """Исключение для случая, когда заявка не найдена"""

    pass

from enum import Enum


class RequestStatus(str, Enum):
    """Статусы выполнения запроса."""

    IN_QUEUE = "in_queue"
    AT_WORK = "at_work"
    IN_DELIVERY = "in_delivery"
    COMPLETED = "completed"

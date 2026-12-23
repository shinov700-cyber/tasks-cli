"""Фабрики фильтров задач через замыкания (Задание 1 ЛР 8).

Задача - словарь с ключами: title, priority, status, days_left.
"""

from typing import Any, Callable, Dict, List

Task = Dict[str, Any]
TaskFilter = Callable[[List[Task]], List[Task]]


def create_priority_filter(min_priority: int) -> TaskFilter:
    """Возвращает фильтр: задачи с приоритетом не ниже min_priority."""
    def priority_filter(tasks: List[Task]) -> List[Task]:
        return [task for task in tasks if task['priority'] >= min_priority]
    priority_filter.__name__ = f'priority>={min_priority}'
    return priority_filter


def create_status_filter(status: str) -> TaskFilter:
    """Возвращает фильтр: задачи с заданным статусом."""
    def status_filter(tasks: List[Task]) -> List[Task]:
        return [task for task in tasks if task['status'] == status]
    status_filter.__name__ = f'status={status}'
    return status_filter


def create_deadline_filter(days_left: int) -> TaskFilter:
    """Возвращает фильтр: задачи, до дедлайна которых не более days_left дней."""
    def deadline_filter(tasks: List[Task]) -> List[Task]:
        return [task for task in tasks if task['days_left'] <= days_left]
    deadline_filter.__name__ = f'days_left<={days_left}'
    return deadline_filter


def create_pipeline(filters: List[TaskFilter]) -> TaskFilter:
    """Возвращает функцию, применяющую фильтры последовательно слева направо."""
    filters = list(filters)

    def pipeline(tasks: List[Task]) -> List[Task]:
        for filter_func in filters:
            tasks = filter_func(tasks)
        return tasks
    pipeline.__name__ = 'pipeline(' + ' -> '.join(f.__name__ for f in filters) + ')'
    return pipeline

"""Класс TaskBoard: хранит задачи и применяет к ним фильтры (Задание 3 ЛР 8)."""

from typing import Any, Dict, List

from ..factories.transformers import Task, TaskFilter


class TaskBoard:
    """Доска задач, ведёт себя как список задач."""

    def __init__(self, tasks: List[Task]) -> None:
        self._tasks = list(tasks)
        self._history: List[str] = []   # имена применённых фильтров

    def __call__(self, filter_func: TaskFilter) -> 'TaskBoard':
        """Применяет фильтр, мутирует доску и пишет имя фильтра в историю."""
        self._tasks = filter_func(self._tasks)
        self._history.append(filter_func.__name__)
        return self

    def __len__(self) -> int:
        return len(self._tasks)

    def __str__(self) -> str:
        titles = ', '.join(task['title'] for task in self._tasks[:3])
        more = ', ...' if len(self._tasks) > 3 else ''
        return f'TaskBoard ({len(self)} задач): {titles}{more}'

    def history(self) -> List[str]:
        """Возвращает список имён применённых фильтров."""
        return list(self._history)

    @property
    def tasks(self) -> List[Task]:
        """Копия текущего списка задач (доступ для CLI)."""
        return list(self._tasks)

    def stats(self) -> Dict[str, Any]:
        """Сводная статистика: количество, статусы, приоритеты, дедлайны."""
        if not self._tasks:
            return {'total': 0}
        priorities = [task['priority'] for task in self._tasks]
        days = [task['days_left'] for task in self._tasks]
        statuses: Dict[str, int] = {}
        for task in self._tasks:
            statuses[task['status']] = statuses.get(task['status'], 0) + 1
        return {
            'total': len(self._tasks),
            'statuses': statuses,
            'priority_min': min(priorities),
            'priority_max': max(priorities),
            'priority_avg': round(sum(priorities) / len(priorities), 2),
            'days_min': min(days),
            'days_max': max(days),
        }

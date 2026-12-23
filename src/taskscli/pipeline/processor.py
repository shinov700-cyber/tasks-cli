"""Класс TaskPipeline: применяет фильтры к задачам по очереди (Задание 4 ЛР 8)."""

from typing import Iterator, List

from ..factories.transformers import Task, TaskFilter


class TaskPipeline:
    """Конвейер: применяет фильтры последовательно и показывает промежуточные шаги."""

    def __init__(self, filters: List[TaskFilter]) -> None:
        self._filters = list(filters)

    def process(self, tasks: List[Task]) -> List[Task]:
        """Применяет все фильтры по порядку, печатая результат каждого шага."""
        current = tasks
        for filter_func in self._filters:
            current = filter_func(current)
            titles = [task['title'] for task in current]
            print(f'  [{filter_func.__name__}] осталось {len(current)}: {titles}')
        return current

    def __len__(self) -> int:
        return len(self._filters)

    def __iter__(self) -> Iterator[TaskFilter]:
        """Итерация по самим фильтрам, а не по результатам."""
        return iter(self._filters)

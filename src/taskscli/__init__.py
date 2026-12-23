"""taskscli - пакет для обработки задач (Task Tracker, ЛР 8 вариант Closure_2)."""

__version__ = "1.0.0"

from .analyzers import TaskBoard
from .pipeline import TaskPipeline

__all__ = ["TaskBoard", "TaskPipeline", "__version__"]

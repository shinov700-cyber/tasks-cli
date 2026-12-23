"""Ввод-вывод и журнал работы утилиты (pathlib, коды выхода, app.log)."""

import functools
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, List

from .factories.transformers import Task, TaskFilter

LOG_FILE = Path('data') / 'app.log'

EXIT_READ_ERROR = 1    # нет файла, это папка, нет прав на чтение
EXIT_WRITE_ERROR = 2   # нет прав на запись
EXIT_FORMAT_ERROR = 3  # битый JSON или неверная структура

# Обязательные поля задачи и их типы
REQUIRED_FIELDS = {'title': str, 'priority': int, 'status': str, 'days_left': int}


class CliError(Exception):
    """Штатная ошибка утилиты: сообщение для пользователя и код выхода."""

    def __init__(self, message: str, exit_code: int) -> None:
        super().__init__(message)
        self.exit_code = exit_code


def write_log(message: str, level: str = 'INFO') -> None:
    """Дописывает строку [YYYY-MM-DD HH:MM:SS] [LEVEL] message в data/app.log."""
    stamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    try:
        LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(LOG_FILE, 'a', encoding='utf-8') as file:
            file.write(f'[{stamp}] [{level}] {message}\n')
    except OSError as error:
        print(f'Предупреждение: не удалось записать журнал: {error}', file=sys.stderr)


def log_filter(filter_func: TaskFilter) -> TaskFilter:
    """Оборачивает фильтр: после вызова пишет в журнал размер до и после."""
    @functools.wraps(filter_func)
    def wrapper(tasks: List[Task]) -> List[Task]:
        result = filter_func(tasks)
        write_log(f'Фильтр {filter_func.__name__}: '
                  f'{len(tasks)} -> {len(result)} задач')
        return result
    return wrapper


def validate_tasks(data: Any) -> None:
    """Проверяет структуру данных, иначе CliError с кодом 3."""
    if not isinstance(data, list):
        raise CliError('Ожидался JSON-список задач', EXIT_FORMAT_ERROR)
    for index, task in enumerate(data, start=1):
        if not isinstance(task, dict):
            raise CliError(f'Задача №{index}: ожидался объект', EXIT_FORMAT_ERROR)
        for field, field_type in REQUIRED_FIELDS.items():
            value = task.get(field)
            # bool является подклассом int, поэтому исключаем его отдельно
            if not isinstance(value, field_type) or isinstance(value, bool):
                raise CliError(f"Задача №{index}: поле '{field}' должно быть "
                               f'{field_type.__name__}', EXIT_FORMAT_ERROR)


def load_data(filepath: str) -> List[Task]:
    """Читает и проверяет JSON-файл с задачами. Пустой файл даёт []."""
    path = Path(filepath)
    if not path.exists():
        raise CliError(f"Файл '{path}' не найден", EXIT_READ_ERROR)
    if not path.is_file():
        raise CliError(f"'{path}' не является файлом, укажите путь к файлу",
                       EXIT_READ_ERROR)
    try:
        text = path.read_text(encoding='utf-8')
    except PermissionError as error:
        raise CliError(f"Нет прав на чтение файла '{path}'", EXIT_READ_ERROR) from error
    except UnicodeDecodeError as error:
        raise CliError(f"Файл '{path}' не в кодировке utf-8", EXIT_FORMAT_ERROR) from error
    except OSError as error:
        raise CliError(f"Не удалось прочитать '{path}': {error}",
                       EXIT_READ_ERROR) from error
    if not text.strip():
        return []
    try:
        data = json.loads(text)
    except json.JSONDecodeError as error:
        raise CliError(f"Файл '{path}' содержит невалидный JSON: {error}",
                       EXIT_FORMAT_ERROR) from error
    validate_tasks(data)
    return data


def save_data(filepath: str, tasks: List[Task]) -> None:
    """Сохраняет задачи в JSON, создавая папки при необходимости."""
    path = Path(filepath)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(tasks, ensure_ascii=False, indent=2),
                        encoding='utf-8')
    except PermissionError as error:
        raise CliError(f"Нет прав на запись в '{path}'", EXIT_WRITE_ERROR) from error
    except OSError as error:
        raise CliError(f"Не удалось записать '{path}': {error}",
                       EXIT_WRITE_ERROR) from error

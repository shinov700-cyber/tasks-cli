#!/usr/bin/env python3
"""CLI-утилита tasks-cli: обработка задач (ЛР 10, на базе ЛР 8 Closure_2)."""

import argparse
import sys
from pathlib import Path
from typing import List, Optional

# Пакет лежит в src/, добавляем его в путь для запуска из корня проекта
sys.path.insert(0, str(Path(__file__).resolve().parent / 'src'))

from taskscli import TaskBoard, TaskPipeline, __version__  # noqa: E402
from taskscli.decorators import log_calls  # noqa: E402
from taskscli.factories import (  # noqa: E402
    create_deadline_filter,
    create_priority_filter,
    create_status_filter,
)
from taskscli.fileio import (  # noqa: E402
    CliError,
    load_data,
    log_filter,
    save_data,
    write_log,
)

DEFAULT_OUTPUT = str(Path('data') / 'output.json')


def parse_args(argv: Optional[List[str]] = None) -> argparse.Namespace:
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        prog='tasks-cli',
        description='CLI-утилита для обработки задач (ЛР 8, Closure_2).',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            'Примеры:\n'
            '  python main.py -i data/input.json --min-priority 4 -v\n'
            '  python main.py -i data/input.json --status open --days-left 3\n'
            '  python main.py -i data/input.json -m analyze --status open\n'
            '  python main.py -i data/input.json -m stats'
        ),
    )
    parser.add_argument('--input', '-i', required=True,
                        help='путь к входному JSON-файлу с задачами')
    parser.add_argument('--output', '-o', default=DEFAULT_OUTPUT,
                        help='путь к выходному файлу (по умолчанию: %(default)s)')
    parser.add_argument('--mode', '-m', choices=['process', 'analyze', 'stats'],
                        default='process',
                        help='режим работы (по умолчанию: %(default)s)')
    parser.add_argument('--verbose', '-v', action='store_true',
                        help='подробный вывод: настройки и логирование вызовов фильтров')
    # Специфичные аргументы = параметры фабрик из Задания 1 ЛР 8
    parser.add_argument('--min-priority', type=int, default=None,
                        help='оставить задачи с приоритетом не ниже N')
    parser.add_argument('--status', type=str, default=None,
                        help='оставить задачи с заданным статусом (open, done)')
    parser.add_argument('--days-left', type=int, default=None,
                        help='оставить задачи, до дедлайна которых не более N дней')
    return parser.parse_args(argv)


def build_filters(args: argparse.Namespace) -> list:
    """Собирает фильтры из аргументов. Не заданный фильтр в конвейер не попадает."""
    filters = []
    if args.min_priority is not None:
        filters.append(create_priority_filter(args.min_priority))
    if args.status is not None:
        filters.append(create_status_filter(args.status))
    if args.days_left is not None:
        filters.append(create_deadline_filter(args.days_left))
    filters = [log_filter(f) for f in filters]
    if args.verbose:
        filters = [log_calls(f) for f in filters]
    return filters


def mode_process(tasks: list, args: argparse.Namespace) -> list:
    """Режим process: прогоняет задачи через конвейер фильтров."""
    filters = build_filters(args)
    if not filters:
        print('Предупреждение: фильтры не заданы, данные без изменений')
        write_log('Фильтры не заданы', 'WARNING')
        return tasks
    return TaskPipeline(filters).process(tasks)


def mode_analyze(tasks: list, args: argparse.Namespace) -> list:
    """Режим analyze: применяет фильтры через TaskBoard, показывает историю."""
    board = TaskBoard(tasks)
    print(board)
    filters = build_filters(args)
    if not filters:
        print('Предупреждение: фильтры не заданы, история будет пустой')
        write_log('Фильтры не заданы', 'WARNING')
    for filter_func in filters:
        board(filter_func)
    print('После применения фильтров:')
    print(board)
    print(f'Задач на доске: {len(board)}')
    print(f'История: {board.history()}')
    return board.tasks


def mode_stats(tasks: list, args: argparse.Namespace) -> list:
    """Режим stats: выводит сводную статистику по задачам."""
    stats = TaskBoard(tasks).stats()
    print(f"Всего задач: {stats['total']}")
    if stats['total']:
        print(f"По статусам: {stats['statuses']}")
        print(f"Приоритет: мин {stats['priority_min']}, "
              f"макс {stats['priority_max']}, ср {stats['priority_avg']}")
        print(f"Дней до дедлайна: от {stats['days_min']} до {stats['days_max']}")
    return tasks


MODES = {'process': mode_process, 'analyze': mode_analyze, 'stats': mode_stats}


def main(argv: Optional[List[str]] = None) -> int:
    """Точка входа: связывает чтение, обработку и запись. Возвращает код выхода."""
    args = parse_args(argv)
    write_log(f'Запуск tasks-cli v{__version__}')
    write_log(f'Аргументы: {vars(args)}')
    if args.verbose:
        print(f'tasks-cli v{__version__}, режим: {args.mode}')
        print(f'Настройки: min_priority={args.min_priority}, '
              f'status={args.status}, days_left={args.days_left}')
    try:
        tasks = load_data(args.input)
        print(f'Загружено задач: {len(tasks)}')
        write_log(f'Загружен файл: {args.input} ({len(tasks)} задач)')
        if not tasks:
            print('Предупреждение: входные данные пусты')
            write_log('Входные данные пусты', 'WARNING')
        result = MODES[args.mode](tasks, args)
        save_data(args.output, result)
        print(f'Результат сохранён: {args.output} ({len(result)} задач)')
        write_log(f'Результат сохранён: {args.output} ({len(result)} задач)')
    except CliError as error:
        print(f'Ошибка: {error}', file=sys.stderr)
        write_log(str(error), 'ERROR')
        return error.exit_code
    write_log('Завершение работы')
    return 0


if __name__ == '__main__':
    sys.exit(main())

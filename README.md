# tasks-cli

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Tests](https://img.shields.io/badge/tests-27%20passed-brightgreen)

CLI-утилита для обработки списка задач: фильтрация, анализ и статистика.
Репозиторий: https://github.com/shinov700-cyber/tasks-cli

## Вариант и предметная область

Вариант ЛР 8: **Closure_2** «Система управления задачами (Task Tracker)».
Задача: словарь с полями `title`, `priority`, `status`, `days_left`.

**Формат входных данных: JSON**, так как задачи - записи с несколькими разнотипными полями.

## Структура проекта

```
tasks-cli/
├── README.md
├── REPORT.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py                      # точка входа (CLI)
├── data/
│   └── input.json               # входные данные (output.json и app.log в .gitignore)
├── src/taskscli/
│   ├── __init__.py
│   ├── fileio.py                # чтение, запись, журнал, коды выхода
│   ├── factories/               # Задание 1 ЛР 8 (фильтры-замыкания)
│   ├── decorators/              # Задание 2 ЛР 8 (log_calls, count_calls, retry)
│   ├── analyzers/               # Задание 3 ЛР 8 (TaskBoard)
│   └── pipeline/                # Задание 4 ЛР 8 (TaskPipeline)
├── tests/
└── examples/demo_usage.sh
```

## Установка

Нужен Python 3.9+. Внешних зависимостей нет (`requirements.txt` содержит только комментарий).

```bash
git clone https://github.com/shinov700-cyber/tasks-cli.git
cd tasks-cli
```

## Примеры запуска

```bash
# 1. process: приоритет не ниже 4, подробный вывод
python main.py -i data/input.json --min-priority 4 -v

# 2. process: открытые задачи с дедлайном не более 3 дней
python main.py -i data/input.json -o data/output.json --status open --days-left 3

# 3. analyze: фильтры через TaskBoard и история операций
python main.py -i data/input.json -m analyze --status open --min-priority 3

# 4. stats: сводная статистика
python main.py -i data/input.json -m stats

# справка
python main.py --help
```

## Формат входного файла

```json
[
  {"title": "Сдать лабу", "priority": 5, "status": "open", "days_left": 2},
  {"title": "Релиз", "priority": 5, "status": "done", "days_left": 7}
]
```

`title`, `status` - строки; `priority`, `days_left` - целые числа.

## Аргументы CLI

| Аргумент | Тип | По умолчанию | Описание |
|---|---|---|---|
| `--input`, `-i` | str | обязателен | путь к входному JSON-файлу |
| `--output`, `-o` | str | `data/output.json` | путь к выходному файлу |
| `--mode`, `-m` | process / analyze / stats | `process` | режим работы |
| `--verbose`, `-v` | флаг | выкл. | настройки и логирование вызовов фильтров (`log_calls`) |
| `--min-priority` | int | нет | приоритет не ниже N (`create_priority_filter`) |
| `--status` | str | нет | задачи с заданным статусом (`create_status_filter`) |
| `--days-left` | int | нет | дедлайн не более N дней (`create_deadline_filter`) |

Режимы: `process` - конвейер фильтров (`TaskPipeline`); `analyze` - применение фильтров
через `TaskBoard` с историей; `stats` - статистика: количество задач, число по статусам,
приоритет (мин / макс / средний), диапазон дней до дедлайна.
Фильтр, который не задан, в конвейер не добавляется; если не задан ни один, выводится предупреждение.

Коды выхода: `0` - успех (в том числе пустой файл), `1` - нет файла / это папка / нет прав
на чтение, `2` - нет прав на запись, `3` - битый JSON или неверная структура.
Журнал работы дописывается в `data/app.log`.

## Тесты

```bash
python -m unittest discover tests -v
```

## Автор

Щинов Никита Антонович, группа - ИТ-5, ЛР 10, 1 курс, «Язык программирования Python».

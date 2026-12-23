# Отчёт по ЛР 10

## Вариант и предметная область

Вариант ЛР 8: Closure_2, предметная область - задачи (Task Tracker).

## Формат входных данных

JSON, так как задачи - записи с несколькими разнотипными полями.

## Аргументы CLI

См. таблицу аргументов в README.md (раздел «Аргументы CLI»).

## git log --graph --oneline --all

```
(вставьте вывод команды после выполнения git_commands.sh)
```

## python -m unittest discover tests -v

```
test_call_applies_filter_and_updates_history (test_analyzers.TestTaskBoard.test_call_applies_filter_and_updates_history) ... ok
test_len (test_analyzers.TestTaskBoard.test_len) ... ok
test_original_list_not_mutated (test_analyzers.TestTaskBoard.test_original_list_not_mutated) ... ok
test_stats (test_analyzers.TestTaskBoard.test_stats) ... ok
test_str_is_readable (test_analyzers.TestTaskBoard.test_str_is_readable) ... ok
test_count_calls_independent_counters (test_decorators.TestDecorators.test_count_calls_independent_counters) ... ok
test_log_calls_keeps_metadata_and_result (test_decorators.TestDecorators.test_log_calls_keeps_metadata_and_result) ... ok
test_retry_raises_last_exception (test_decorators.TestDecorators.test_retry_raises_last_exception) ... ok
test_retry_succeeds_after_failures (test_decorators.TestDecorators.test_retry_succeeds_after_failures) ... ok
test_closures_are_independent (test_factories.TestFilters.test_closures_are_independent) ... ok
test_deadline_filter (test_factories.TestFilters.test_deadline_filter) ... ok
test_empty_input (test_factories.TestFilters.test_empty_input) ... ok
test_priority_filter (test_factories.TestFilters.test_priority_filter) ... ok
test_status_filter (test_factories.TestFilters.test_status_filter) ... ok
test_empty_pipeline_keeps_data (test_factories.TestPipelineFactory.test_empty_pipeline_keeps_data) ... ok
test_sequential_application (test_factories.TestPipelineFactory.test_sequential_application) ... ok
test_broken_json_code_3 (test_fileio.TestLoadData.test_broken_json_code_3) ... ok
test_directory_code_1 (test_fileio.TestLoadData.test_directory_code_1) ... ok
test_empty_file_returns_empty_list (test_fileio.TestLoadData.test_empty_file_returns_empty_list) ... ok
test_missing_file_code_1 (test_fileio.TestLoadData.test_missing_file_code_1) ... ok
test_valid_file (test_fileio.TestLoadData.test_valid_file) ... ok
test_wrong_structure_code_3 (test_fileio.TestLoadData.test_wrong_structure_code_3) ... ok
test_creates_missing_directories (test_fileio.TestSaveData.test_creates_missing_directories) ... ok
test_permission_error_code_2 (test_fileio.TestSaveData.test_permission_error_code_2) ... ok
test_iter_returns_filters (test_pipeline.TestTaskPipeline.test_iter_returns_filters) ... ok
test_len (test_pipeline.TestTaskPipeline.test_len) ... ok
test_process_applies_filters_in_order_and_logs (test_pipeline.TestTaskPipeline.test_process_applies_filters_in_order_and_logs) ... ok

----------------------------------------------------------------------
Ran 27 tests in 0.009s

OK
```

## Проверка сценариев (код выхода)

```
$ python main.py -i data/input.json -o data/output.json
Загружено задач: 8
Предупреждение: фильтры не заданы, данные без изменений
Результат сохранён: data/output.json (8 задач)
exit code: 0

$ python main.py -i missing.json
Ошибка: Файл 'missing.json' не найден
exit code: 1

$ python main.py -i data/
Ошибка: 'data' не является файлом, укажите путь к файлу
exit code: 1

$ python main.py -i data/empty.json
Загружено задач: 0
Предупреждение: входные данные пусты
Предупреждение: фильтры не заданы, данные без изменений
Результат сохранён: data/output.json (0 задач)
exit code: 0

$ python main.py -i data/broken.json
Ошибка: Файл 'data/broken.json' содержит невалидный JSON: Expecting property name enclosed in double quotes: line 1 column 3 (char 2)
exit code: 3

```

Нет прав на запись (код 2): в тестах эмулируется (tests/test_fileio.py::test_permission_error_code_2);
вручную: python main.py -i data/input.json -o /root/out.json (на Linux/macOS под обычным пользователем).

## Пример data/app.log

```
[2026-12-12 14:39:26] [INFO] Запуск tasks-cli v1.0.0
[2026-12-12 14:39:26] [INFO] Аргументы: {'input': 'data/input.json', 'output': 'data/output.json', 'mode': 'process', 'verbose': False, 'min_priority': None, 'status': None, 'days_left': None}
[2026-12-12 14:39:26] [INFO] Загружен файл: data/input.json (8 задач)
[2026-12-12 14:39:26] [WARNING] Фильтры не заданы
[2026-12-12 14:39:26] [INFO] Результат сохранён: data/output.json (8 задач)
[2026-12-12 14:39:26] [INFO] Завершение работы
[2026-12-12 14:39:26] [INFO] Запуск tasks-cli v1.0.0
[2026-12-12 14:39:26] [INFO] Аргументы: {'input': 'missing.json', 'output': 'data/output.json', 'mode': 'process', 'verbose': False, 'min_priority': None, 'status': None, 'days_left': None}
```

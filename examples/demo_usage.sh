#!/bin/bash
# Примеры запуска tasks-cli (запускать из корня проекта)

echo "=== 1. process: приоритет >= 4, подробный вывод ==="
python main.py -i data/input.json --min-priority 4 -v

echo
echo "=== 2. process: открытые задачи с дедлайном до 3 дней ==="
python main.py -i data/input.json -o data/output.json --status open --days-left 3

echo
echo "=== 3. analyze: история применённых фильтров ==="
python main.py -i data/input.json -m analyze --status open --min-priority 3

echo
echo "=== 4. stats: сводная статистика ==="
python main.py -i data/input.json -m stats

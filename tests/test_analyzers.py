"""Дымовые тесты класса TaskBoard."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'src'))

from taskscli.analyzers import TaskBoard  # noqa: E402
from taskscli.factories import create_priority_filter  # noqa: E402

TASKS = [
    {'title': 'A', 'priority': 5, 'status': 'open', 'days_left': 2},
    {'title': 'B', 'priority': 3, 'status': 'done', 'days_left': 4},
    {'title': 'C', 'priority': 1, 'status': 'open', 'days_left': 9},
    {'title': 'D', 'priority': 4, 'status': 'open', 'days_left': 1},
]


class TestTaskBoard(unittest.TestCase):
    """Проверка __call__, __len__, __str__, history и stats."""

    def test_len(self):
        self.assertEqual(len(TaskBoard(TASKS)), 4)

    def test_call_applies_filter_and_updates_history(self):
        board = TaskBoard(TASKS)
        board(create_priority_filter(4))
        self.assertEqual(len(board), 2)
        self.assertEqual(board.history(), ['priority>=4'])

    def test_str_is_readable(self):
        text = str(TaskBoard(TASKS))
        self.assertNotIn('object at', text)
        self.assertIn('...', text)  # задач больше трёх

    def test_stats(self):
        stats = TaskBoard(TASKS).stats()
        self.assertEqual(stats['total'], 4)
        self.assertEqual(stats['statuses'], {'open': 3, 'done': 1})
        self.assertEqual(stats['priority_max'], 5)
        self.assertEqual(stats['days_min'], 1)

    def test_original_list_not_mutated(self):
        board = TaskBoard(TASKS)
        board(create_priority_filter(5))
        self.assertEqual(len(TASKS), 4)


if __name__ == '__main__':
    unittest.main()

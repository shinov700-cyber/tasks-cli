"""Дымовые тесты фабрик фильтров задач."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'src'))

from taskscli.factories import (  # noqa: E402
    create_deadline_filter,
    create_pipeline,
    create_priority_filter,
    create_status_filter,
)

TASKS = [
    {'title': 'A', 'priority': 5, 'status': 'open', 'days_left': 2},
    {'title': 'B', 'priority': 3, 'status': 'done', 'days_left': 4},
    {'title': 'C', 'priority': 1, 'status': 'open', 'days_left': 9},
]


class TestFilters(unittest.TestCase):
    """Проверка отдельных фильтров."""

    def test_priority_filter(self):
        result = create_priority_filter(3)(TASKS)
        self.assertEqual([t['title'] for t in result], ['A', 'B'])

    def test_status_filter(self):
        result = create_status_filter('open')(TASKS)
        self.assertEqual([t['title'] for t in result], ['A', 'C'])

    def test_deadline_filter(self):
        result = create_deadline_filter(4)(TASKS)
        self.assertEqual([t['title'] for t in result], ['A', 'B'])

    def test_empty_input(self):
        self.assertEqual(create_priority_filter(1)([]), [])

    def test_closures_are_independent(self):
        high = create_priority_filter(5)
        low = create_priority_filter(1)
        self.assertEqual(len(high(TASKS)), 1)
        self.assertEqual(len(low(TASKS)), 3)


class TestPipelineFactory(unittest.TestCase):
    """Проверка create_pipeline."""

    def test_sequential_application(self):
        pipeline = create_pipeline([create_status_filter('open'),
                                    create_priority_filter(3)])
        self.assertEqual([t['title'] for t in pipeline(TASKS)], ['A'])

    def test_empty_pipeline_keeps_data(self):
        self.assertEqual(create_pipeline([])(TASKS), TASKS)


if __name__ == '__main__':
    unittest.main()

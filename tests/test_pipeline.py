"""Дымовые тесты класса TaskPipeline."""

import contextlib
import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'src'))

from taskscli.factories import (  # noqa: E402
    create_priority_filter,
    create_status_filter,
)
from taskscli.pipeline import TaskPipeline  # noqa: E402

TASKS = [
    {'title': 'A', 'priority': 5, 'status': 'open', 'days_left': 2},
    {'title': 'B', 'priority': 3, 'status': 'done', 'days_left': 4},
]


class TestTaskPipeline(unittest.TestCase):
    """Проверка process, __len__ и __iter__."""

    def test_process_applies_filters_in_order_and_logs(self):
        pipeline = TaskPipeline([create_status_filter('open'),
                                 create_priority_filter(4)])
        with contextlib.redirect_stdout(io.StringIO()) as out:
            result = pipeline.process(TASKS)
        self.assertEqual([t['title'] for t in result], ['A'])
        self.assertIn('status=open', out.getvalue())

    def test_len(self):
        pipeline = TaskPipeline([create_status_filter('open'),
                                 create_priority_filter(4)])
        self.assertEqual(len(pipeline), 2)

    def test_iter_returns_filters(self):
        filters = [create_status_filter('open')]
        self.assertEqual(list(TaskPipeline(filters)), filters)


if __name__ == '__main__':
    unittest.main()

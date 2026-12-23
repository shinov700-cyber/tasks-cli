"""Дымовые тесты декораторов."""

import contextlib
import io
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'src'))

from taskscli.decorators import count_calls, log_calls, retry  # noqa: E402


class TestDecorators(unittest.TestCase):
    """Проверка log_calls, count_calls и retry."""

    def test_log_calls_keeps_metadata_and_result(self):
        @log_calls
        def add(a, b):
            """Сумма."""
            return a + b

        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(add(3, 5), 8)
        self.assertEqual(add.__name__, 'add')
        self.assertEqual(add.__doc__, 'Сумма.')
        self.assertIn('[LOG]', out.getvalue())

    def test_count_calls_independent_counters(self):
        @count_calls
        def first():
            return 1

        @count_calls
        def second():
            return 2

        first()
        first()
        second()
        self.assertEqual(first.call_count, 2)
        self.assertEqual(second.call_count, 1)

    def test_retry_succeeds_after_failures(self):
        state = {'n': 0}

        @retry(times=3)
        def flaky():
            state['n'] += 1
            if state['n'] < 3:
                raise ValueError('ошибка')
            return 'ok'

        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(flaky(), 'ok')

    def test_retry_raises_last_exception(self):
        @retry(times=2)
        def always_fails():
            raise ValueError('постоянная ошибка')

        with contextlib.redirect_stdout(io.StringIO()):
            with self.assertRaises(ValueError):
                always_fails()


if __name__ == '__main__':
    unittest.main()

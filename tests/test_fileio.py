"""Тесты чтения, записи и кодов выхода."""

import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'src'))

from taskscli.fileio import CliError, load_data, save_data  # noqa: E402

TASK = {'title': 'A', 'priority': 1, 'status': 'open', 'days_left': 2}


class TestLoadData(unittest.TestCase):
    """Сценарии чтения входного файла."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_missing_file_code_1(self):
        with self.assertRaises(CliError) as ctx:
            load_data(str(self.dir / 'nope.json'))
        self.assertEqual(ctx.exception.exit_code, 1)

    def test_directory_code_1(self):
        with self.assertRaises(CliError) as ctx:
            load_data(str(self.dir))
        self.assertEqual(ctx.exception.exit_code, 1)

    def test_empty_file_returns_empty_list(self):
        path = self.dir / 'empty.json'
        path.write_text('\n', encoding='utf-8')
        self.assertEqual(load_data(str(path)), [])

    def test_broken_json_code_3(self):
        path = self.dir / 'broken.json'
        path.write_text('{ битый json', encoding='utf-8')
        with self.assertRaises(CliError) as ctx:
            load_data(str(path))
        self.assertEqual(ctx.exception.exit_code, 3)

    def test_wrong_structure_code_3(self):
        path = self.dir / 'wrong.json'
        path.write_text(json.dumps([{'title': 'A'}]), encoding='utf-8')
        with self.assertRaises(CliError) as ctx:
            load_data(str(path))
        self.assertEqual(ctx.exception.exit_code, 3)

    def test_valid_file(self):
        path = self.dir / 'ok.json'
        path.write_text(json.dumps([TASK]), encoding='utf-8')
        self.assertEqual(load_data(str(path)), [TASK])


class TestSaveData(unittest.TestCase):
    """Сценарии записи выходного файла."""

    def test_creates_missing_directories(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / 'a' / 'b' / 'out.json'
            save_data(str(target), [TASK])
            self.assertTrue(target.is_file())

    def test_permission_error_code_2(self):
        with mock.patch.object(Path, 'write_text', side_effect=PermissionError):
            with self.assertRaises(CliError) as ctx:
                save_data('data/out.json', [TASK])
        self.assertEqual(ctx.exception.exit_code, 2)


if __name__ == '__main__':
    unittest.main()

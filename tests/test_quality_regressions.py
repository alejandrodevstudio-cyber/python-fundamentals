"""Regression and CLI integration tests for the educational applications."""
import json
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from projects.financial_tracker import balance
from projects.inventory_manager import Inventory
from projects.data_analytics_engine import analyse
from projects.task_management_system import TaskStore


class QualityTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def test_invalid_decimal(self):
        with self.assertRaises(ValueError):
            balance([('income', 'invalid')])

    def test_nonfinite_decimal(self):
        with self.assertRaises(ValueError):
            balance([('income', 'Infinity')])

    def test_inventory_nonstring_name(self):
        with self.assertRaises(ValueError):
            Inventory().add(None, 1)

    def test_inventory_boolean_quantity(self):
        with self.assertRaises(ValueError):
            Inventory().add('Pen', True)

    def test_inventory_invalid_remove_name(self):
        with self.assertRaises(ValueError):
            Inventory().remove([], 1)

    def test_csv_short_row(self):
        p = self.root / 'data.csv'
        p.write_text('name,sales\nPen\n', encoding='utf-8')
        with self.assertRaises(ValueError):
            analyse(p, 'sales')

    def test_csv_extra_field(self):
        p = self.root / 'data.csv'
        p.write_text('sales\n2,3\n', encoding='utf-8')
        with self.assertRaises(ValueError):
            analyse(p, 'sales')

    def test_duplicate_task_ids(self):
        p = self.root / 'tasks.json'
        task = {'id': 1, 'title': 'Study', 'done': False}
        p.write_text(json.dumps([task, task]), encoding='utf-8')
        with self.assertRaises(ValueError):
            TaskStore(p)

    def test_nonpositive_task_id(self):
        p = self.root / 'tasks.json'
        p.write_text(json.dumps([{'id': 0, 'title': 'Study', 'done': False}]), encoding='utf-8')
        with self.assertRaises(ValueError):
            TaskStore(p)

    def test_boolean_completion_id(self):
        store = TaskStore(self.root / 'tasks.json')
        store.add('Study')
        with self.assertRaises(ValueError):
            store.complete(True)

    def test_failed_replace_preserves_file(self):
        p = self.root / 'tasks.json'
        store = TaskStore(p)
        store.add('Study')
        original = p.read_bytes()
        with patch('projects.task_management_system.os.replace', side_effect=OSError('simulated failure')):
            with self.assertRaises(OSError):
                store.add('Another')
        self.assertEqual(p.read_bytes(), original)
        self.assertEqual(len(store.tasks), 1)
        self.assertEqual(list(self.root.iterdir()), [p])

    def test_failed_completion_preserves_state(self):
        store = TaskStore(self.root / 'tasks.json')
        store.add('Study')
        with patch('projects.task_management_system.os.replace', side_effect=OSError('simulated failure')):
            with self.assertRaises(OSError):
                store.complete(1)
        self.assertFalse(store.tasks[0]['done'])
        self.assertFalse(TaskStore(store.path).tasks[0]['done'])

    def cli(self, module, *args):
        result = subprocess.run([sys.executable, '-m', 'projects.' + module, *map(str, args)],
                                cwd=Path(__file__).resolve().parents[1],
                                capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_cli_finance(self):
        self.assertIn('Balance: 80.00', self.cli('financial_tracker', '--income', '100', '--expense', '20'))

    def test_cli_inventory(self):
        self.assertIn("'Pen': 2", self.cli('inventory_manager', '--add', 'Pen', '3', '--remove', 'Pen', '1'))

    def test_cli_analytics(self):
        p = self.root / 'sales.csv'
        p.write_text('sales\n2\n4\n', encoding='utf-8')
        self.assertIn("'mean': 3", self.cli('data_analytics_engine', p, 'sales'))

    def test_cli_file_preview(self):
        p = self.root / 'note.txt'
        p.write_text('safe', encoding='utf-8')
        self.assertIn('Preview only', self.cli('file_automation_toolkit', self.root))
        self.assertEqual(p.read_text(), 'safe')
        self.assertEqual(list(self.root.iterdir()), [p])

    def test_cli_tasks(self):
        p = self.root / 'tasks.json'
        self.cli('task_management_system', p, 'add', 'Study')
        self.cli('task_management_system', p, 'complete', '1')
        self.assertTrue(json.loads(self.cli('task_management_system', p, 'list'))[0]['done'])

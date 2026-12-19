import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from decimal import Decimal
from projects.financial_tracker import balance
from projects.inventory_manager import Inventory
from projects.data_analytics_engine import analyse
from projects.file_automation_toolkit import organisation_plan
from projects.task_management_system import TaskStore

class TestFinance(unittest.TestCase):
    def test_empty(self): self.assertEqual(balance([]), Decimal('0'))
    def test_balance(self): self.assertEqual(balance([('income','100.10'),('expense','20.20')]), Decimal('79.90'))
    def test_precision(self): self.assertEqual(balance([('income','0.1'),('income','0.2')]), Decimal('0.3'))
    def test_negative(self):
        with self.assertRaises(ValueError): balance([('income','-1')])
    def test_invalid_kind(self):
        with self.assertRaises(ValueError): balance([('unknown','1')])

class TestInventory(unittest.TestCase):
    def setUp(self): self.inventory = Inventory()
    def test_add(self):
        self.inventory.add('Pen', 2); self.assertEqual(self.inventory.snapshot(), {'Pen':2})
    def test_accumulate(self):
        self.inventory.add('Pen', 2); self.inventory.add('Pen', 3); self.assertEqual(self.inventory.snapshot()['Pen'], 5)
    def test_remove(self):
        self.inventory.add('Pen', 2); self.inventory.remove('Pen', 2); self.assertEqual(self.inventory.snapshot()['Pen'], 0)
    def test_insufficient(self):
        with self.assertRaises(ValueError): self.inventory.remove('Pen', 1)
    def test_invalid(self):
        with self.assertRaises(ValueError): self.inventory.add('Pen', 0)

class TestFiles(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory(); self.addCleanup(self.temp.cleanup); self.root = Path(self.temp.name)
    def csv(self, text):
        path = self.root / 'data.csv'; path.write_text(text, encoding='utf-8'); return path
    def test_statistics(self): self.assertEqual(analyse(self.csv('sales\n2\n4\n6\n'), 'sales'), {'count':3,'mean':4,'median':4,'min':2,'max':6})
    def test_unknown_column(self):
        with self.assertRaises(ValueError): analyse(self.csv('sales\n2\n'), 'missing')
    def test_empty_csv(self):
        with self.assertRaises(ValueError): analyse(self.csv('sales\n'), 'sales')
    def test_nonfinite(self):
        with self.assertRaises(ValueError): analyse(self.csv('sales\nNaN\n'), 'sales')
    def test_invalid_number(self):
        with self.assertRaises(ValueError): analyse(self.csv('sales\nabc\n'), 'sales')
    def test_plan(self):
        (self.root/'note.TXT').touch(); self.assertEqual(organisation_plan(self.root), [('note.TXT',str(Path('txt')/'note.TXT'))])
    def test_no_extension(self):
        (self.root/'README').touch(); self.assertEqual(organisation_plan(self.root), [('README',str(Path('other')/'README'))])
    def test_ignore_directory(self):
        (self.root/'folder').mkdir(); self.assertEqual(organisation_plan(self.root), [])
    def test_no_mutation(self):
        path=self.root/'note.txt'; path.write_text('safe'); organisation_plan(self.root); self.assertEqual(path.read_text(),'safe')
    def test_missing_directory(self):
        with self.assertRaises(ValueError): organisation_plan(self.root/'missing')
    def test_tasks_empty(self): self.assertEqual(TaskStore(self.root/'tasks.json').tasks, [])
    def test_task_persistence(self):
        path=self.root/'tasks.json'; TaskStore(path).add('Study'); self.assertEqual(TaskStore(path).tasks[0]['title'],'Study')
    def test_complete(self):
        path=self.root/'tasks.json'; store=TaskStore(path); store.complete(store.add('Study')); self.assertTrue(TaskStore(path).tasks[0]['done'])
    def test_empty_title(self):
        with self.assertRaises(ValueError): TaskStore(self.root/'tasks.json').add(' ')
    def test_unknown_task(self):
        with self.assertRaises(KeyError): TaskStore(self.root/'tasks.json').complete(99)

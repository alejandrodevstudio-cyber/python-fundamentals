"""Reference examples; run from root with python -m solutions.20_practical_applications."""
from pathlib import Path
from tempfile import TemporaryDirectory
from projects.financial_tracker import balance
from projects.inventory_manager import Inventory
from projects.data_analytics_engine import analyse
from projects.file_automation_toolkit import organisation_plan
from projects.task_management_system import TaskStore
print(balance([('income',100),('expense',20)]))
inventory=Inventory(); inventory.add('Pen',3); inventory.remove('Pen',1); print(inventory.snapshot())
with TemporaryDirectory() as directory:
    root=Path(directory); csv=root/'sales.csv'; csv.write_text('sales\n2\n4\n',encoding='utf-8')
    print(analyse(csv,'sales')); (root/'note.txt').touch(); print(organisation_plan(root))
    store=TaskStore(root/'tasks.json'); store.complete(store.add('Study')); print(store.tasks)

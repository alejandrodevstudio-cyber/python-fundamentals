"""Persist a small personal task list in a local JSON file."""
import argparse
import json
from pathlib import Path

class TaskStore:
    def __init__(self, path):
        self.path = Path(path)
        self.tasks = json.loads(self.path.read_text(encoding='utf-8')) if self.path.exists() else []
        if not isinstance(self.tasks, list) or any(not isinstance(t, dict) or type(t.get('id')) is not int or not isinstance(t.get('title'), str) or type(t.get('done')) is not bool for t in self.tasks):
            raise ValueError('Invalid task file')

    def save(self):
        self.path.write_text(json.dumps(self.tasks, indent=2), encoding='utf-8')

    def add(self, title):
        if not title.strip():
            raise ValueError('Empty title')
        task_id = max((t['id'] for t in self.tasks), default=0) + 1
        self.tasks.append({'id': task_id, 'title': title, 'done': False})
        self.save()
        return task_id

    def complete(self, task_id):
        for task in self.tasks:
            if task['id'] == task_id:
                task['done'] = True
                self.save()
                return
        raise KeyError(task_id)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', help='Dedicated JSON task file')
    parser.add_argument('action', choices=['add', 'complete', 'list'])
    parser.add_argument('value', nargs='?')
    args = parser.parse_args()
    store = TaskStore(args.path)
    if args.action == 'add':
        store.add(args.value or '')
    elif args.action == 'complete':
        if args.value is None:
            parser.error('complete requires an ID')
        store.complete(int(args.value))
    print(json.dumps(store.tasks, indent=2))

if __name__ == '__main__':
    main()

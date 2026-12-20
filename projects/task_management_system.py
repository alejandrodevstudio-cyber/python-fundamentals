"""Persist a small personal task list in a local JSON file."""
import argparse
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

class TaskStore:
    def __init__(self, path):
        self.path = Path(path)
        self.tasks = json.loads(self.path.read_text(encoding='utf-8')) if self.path.exists() else []
        if not isinstance(self.tasks, list) or any(
            not isinstance(t, dict) or type(t.get('id')) is not int
            or t['id'] <= 0 or not isinstance(t.get('title'), str)
            or not t['title'].strip() or type(t.get('done')) is not bool
            for t in self.tasks
        ):
            raise ValueError('Invalid task file')
        if len({t['id'] for t in self.tasks}) != len(self.tasks):
            raise ValueError('Duplicate task IDs')

    def save(self):
        # Write beside the destination so replacement stays on the same filesystem.
        temporary = None
        try:
            with NamedTemporaryFile(mode='w', encoding='utf-8', dir=self.path.parent,
                                    prefix='.tasks-', suffix='.tmp', delete=False) as handle:
                temporary = Path(handle.name)
                json.dump(self.tasks, handle, indent=2)
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporary, self.path)
        finally:
            if temporary is not None:
                temporary.unlink(missing_ok=True)

    def add(self, title):
        if not isinstance(title, str) or not title.strip():
            raise ValueError('Empty title')
        task_id = max((t['id'] for t in self.tasks), default=0) + 1
        self.tasks.append({'id': task_id, 'title': title, 'done': False})
        try:
            self.save()
        except OSError:
            self.tasks.pop()
            raise
        return task_id

    def complete(self, task_id):
        if type(task_id) is not int or task_id <= 0:
            raise ValueError('Invalid task ID')
        for task in self.tasks:
            if task['id'] == task_id:
                previous = task['done']
                task['done'] = True
                try:
                    self.save()
                except OSError:
                    task['done'] = previous
                    raise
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

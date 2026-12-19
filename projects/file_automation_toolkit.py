"""Preview a file organisation plan without modifying user files."""
import argparse
from pathlib import Path

def organisation_plan(directory):
    root = Path(directory)
    if not root.is_dir():
        raise ValueError('Expected a directory')
    plan = []
    for item in sorted(root.iterdir()):
        if item.is_file() and not item.is_symlink():
            extension = item.suffix.lower().lstrip('.') or 'other'
            target = root / extension / item.name
            plan.append((item.name, str(target.relative_to(root))))
    return plan

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory')
    args = parser.parse_args()
    for source, target in organisation_plan(args.directory):
        print(f'{source} -> {target}')
    print('Preview only; no files moved.')

if __name__ == '__main__':
    main()

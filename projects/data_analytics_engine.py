"""Calculate descriptive statistics for a numeric CSV column."""
import argparse
import csv
import math
from statistics import mean, median

def analyse(path, column):
    with open(path, encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle)
        if column not in (reader.fieldnames or []):
            raise ValueError('Unknown column')
        values = [float(row[column]) for row in reader]
    if not values or not all(math.isfinite(x) for x in values):
        raise ValueError('Expected finite numeric data')
    return {'count': len(values), 'mean': mean(values), 'median': median(values),
            'min': min(values), 'max': max(values)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path')
    parser.add_argument('column')
    args = parser.parse_args()
    print(analyse(args.path, args.column))

if __name__ == '__main__':
    main()

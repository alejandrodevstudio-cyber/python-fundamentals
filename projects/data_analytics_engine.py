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
        values = []
        for row in reader:
            if None in row or any(value is None for value in row.values()):
                raise ValueError(f"Malformed CSV row at line {reader.line_num}")
            try:
                values.append(float(row[column]))
            except (TypeError, ValueError) as exc:
                raise ValueError(f"Invalid numeric value at line {reader.line_num}") from exc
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

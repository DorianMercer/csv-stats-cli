#!/usr/bin/env python
# csvstats - print simple statistics for a CSV file

import csv
import sys


def read_rows(path):
    f = open(path)
    reader = csv.DictReader(f)
    rows = list(reader)
    f.close()
    return reader.fieldnames, rows


def to_number(value):
    try:
        return float(value)
    except (ValueError, TypeError):
        return None


def column_numbers(rows, column):
    numbers = []
    for row in rows:
        n = to_number(row.get(column))
        if n is not None:
            numbers.append(n)
    return numbers


def stats(numbers):
    if not numbers:
        return None
    total = sum(numbers)
    return {
        'count': len(numbers),
        'sum': total,
        'min': min(numbers),
        'max': max(numbers),
        'mean': total / len(numbers),
    }


def numeric_columns(fieldnames, rows):
    cols = []
    for name in fieldnames:
        if column_numbers(rows, name):
            cols.append(name)
    return cols


def main():
    path = sys.argv[1]
    fieldnames, rows = read_rows(path)
    print("rows: %d" % len(rows))
    for column in numeric_columns(fieldnames, rows):
        s = stats(column_numbers(rows, column))
        print("%s: count=%d sum=%g min=%g max=%g mean=%g"
              % (column, s['count'], s['sum'], s['min'], s['max'], s['mean']))


if __name__ == '__main__':
    main()

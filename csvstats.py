#!/usr/bin/env python
# csvstats - print simple statistics for a CSV file

import csv
import argparse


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


def format_stats(column, s):
    return "%-12s count=%d sum=%.2f min=%.2f max=%.2f mean=%.2f" % (
        column, s['count'], s['sum'], s['min'], s['max'], s['mean'])


def main(argv=None):
    parser = argparse.ArgumentParser(description='Print statistics for numeric CSV columns.')
    parser.add_argument('file', help='path to a CSV file')
    parser.add_argument('--column', help='only show this column')
    args = parser.parse_args(argv)

    try:
        fieldnames, rows = read_rows(args.file)
    except IOError:
        print("could not read file: " + args.file)
        return 1
    print("rows: %d" % len(rows))
    if args.column:
        columns = [args.column]
    else:
        columns = numeric_columns(fieldnames, rows)
    for column in columns:
        s = stats(column_numbers(rows, column))
        if s:
            print(format_stats(column, s))
        else:
            print("%-12s no numeric values" % column)


if __name__ == '__main__':
    main()

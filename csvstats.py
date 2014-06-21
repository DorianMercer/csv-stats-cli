#!/usr/bin/env python
# csvstats - print simple statistics for a CSV file

import csv


def read_rows(path):
    f = open(path)
    reader = csv.DictReader(f)
    rows = list(reader)
    f.close()
    return reader.fieldnames, rows


def main():
    path = sys.argv[1]
    fieldnames, rows = read_rows(path)
    print("rows: %d" % len(rows))
    print("columns: " + ", ".join(fieldnames))


if __name__ == '__main__':
    import sys
    main()

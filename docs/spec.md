# Spec

csvstats reads a CSV file and prints, for each numeric column,
its count, sum, min, max and mean.

## Options
- positional: path to the CSV file
- `--column NAME`: only show one column

Non-numeric values are skipped. A column with no numbers is reported as such.
A missing file prints an error instead of a traceback.

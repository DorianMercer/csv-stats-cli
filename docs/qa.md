# QA checklist

- [ ] prints the number of rows
- [ ] prints count/sum/min/max/mean for each numeric column
- [ ] `--column` shows a single column
- [ ] non-numeric values are skipped
- [ ] missing file prints an error instead of a traceback

Run `python test_csvstats.py` - it should print "all tests passed".

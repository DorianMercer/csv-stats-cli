# simple tests - run with: python test_csvstats.py
import csvstats


def check(cond, msg):
    if not cond:
        print("FAIL: " + msg)
        raise SystemExit(1)


rows = [
    {'name': 'a', 'price': '10', 'qty': '2'},
    {'name': 'b', 'price': '20', 'qty': '5'},
    {'name': 'c', 'price': 'n/a', 'qty': '3'},
]

check(csvstats.column_numbers(rows, 'price') == [10.0, 20.0],
      'column_numbers skips non-numeric')

s = csvstats.stats([10.0, 20.0])
check(s['count'] == 2, 'count')
check(s['sum'] == 30.0, 'sum')
check(s['min'] == 10.0 and s['max'] == 20.0, 'min/max')
check(s['mean'] == 15.0, 'mean')

check(csvstats.stats([]) is None, 'empty stats is None')
check(csvstats.to_number('x') is None, 'to_number handles junk')

cols = csvstats.numeric_columns(['name', 'price', 'qty'], rows)
check('price' in cols and 'qty' in cols and 'name' not in cols, 'numeric columns')

print("all tests passed")

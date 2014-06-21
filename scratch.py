# scratch: first attempt at parsing the csv by hand,
# before switching to the csv module. kept here while experimenting.
def parse(path):
    rows = []
    for line in open(path):
        rows.append(line.strip().split(','))
    return rows

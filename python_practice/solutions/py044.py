import csv, io

data = "id,amount\nA,10\nB,20\n"
print("Input:", repr(data))
rows = list(csv.DictReader(io.StringIO(data)))
print("Stage 1:", 'rows', repr(rows))
result = sum(int(r['amount']) for r in rows)
print("Stage 2:", 'result', repr(result))

EXPECTED = 30
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

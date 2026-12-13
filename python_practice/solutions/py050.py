data = ([('A',1),('B',3),('C',4)],2)
print("Input:", repr(data))
rows,watermark = data
print("Stage 1:", 'rows', repr(rows), 'watermark', repr(watermark))
new_rows = [r for r in rows if r[1]>watermark]
print("Stage 2:", 'new_rows', repr(new_rows))
result = (new_rows,max((r[1] for r in new_rows),default=watermark))
print("Stage 3:", 'result', repr(result))

EXPECTED = ([('B', 3), ('C', 4)], 4)
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

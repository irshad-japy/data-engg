data = "swiss"
print("Input:", repr(data))
counts = {c:data.count(c) for c in data}
print("Stage 1:", 'counts', repr(counts))
result = next((c for c in data if counts[c]==1), None)
print("Stage 2:", 'result', repr(result))

EXPECTED = 'w'
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

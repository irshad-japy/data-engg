data = "banana"
print("Input:", repr(data))
counts = {}
print("Stage 1:", 'counts', repr(counts))
for c in data: counts[c] = counts.get(c, 0) + 1
print("Stage 2:", 'counts', repr(counts), 'c', repr(c))
result = counts
print("Stage 3:", 'result', repr(result))

EXPECTED = {'b': 1, 'a': 3, 'n': 2}
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

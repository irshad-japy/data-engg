from collections import Counter

data = ['A','B','A','C','A','B']
print("Input:", repr(data))
counts = Counter(data)
print("Stage 1:", 'counts', repr(counts))
result = counts.most_common(2)
print("Stage 2:", 'result', repr(result))

EXPECTED = [('A', 3), ('B', 2)]
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

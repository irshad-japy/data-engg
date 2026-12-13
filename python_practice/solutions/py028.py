data = [[1,2],[],[3,4]]
print("Input:", repr(data))
result = [item for group in data for item in group]
print("Stage 1:", 'result', repr(result))

EXPECTED = [1, 2, 3, 4]
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

data = [[1,2],[3,4]]
print("Input:", repr(data))
result = [[x*10 for x in row] for row in data]
print("Stage 1:", 'result', repr(result))

EXPECTED = [[10, 20], [30, 40]]
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

data = [3,1,3,2,1]
print("Input:", repr(data))
result = list(dict.fromkeys(data))
print("Stage 1:", 'result', repr(result))

EXPECTED = [3, 1, 2]
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

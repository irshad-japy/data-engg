data = ('A',10,20,30)
print("Input:", repr(data))
key,*values = data
print("Stage 1:", 'key', repr(key), 'values', repr(values))
result = (key,sum(values))
print("Stage 2:", 'result', repr(result))

EXPECTED = ('A', 60)
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

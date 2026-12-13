data = [10,20,30]
print("Input:", repr(data))
it = iter(data)
first = next(it)
print("Stage 2:", 'first', repr(first))
result = (first,list(it))
print("Stage 3:", 'result', repr(result))

EXPECTED = (10, [20, 30])
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

data = (10,20)
print("Input:", repr(data))
a,b = data
print("Stage 1:", 'a', repr(a), 'b', repr(b))
a,b = b,a
print("Stage 2:", 'a', repr(a), 'b', repr(b))
result = (a,b)
print("Stage 3:", 'result', repr(result))

EXPECTED = (20, 10)
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

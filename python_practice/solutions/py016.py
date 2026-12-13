data = (48,18)
print("Input:", repr(data))
a,b = data
print("Stage 1:", 'a', repr(a), 'b', repr(b))
while b: a,b = b,a%b
print("Stage 2:", 'a', repr(a), 'b', repr(b))
result = a
print("Stage 3:", 'result', repr(result))

EXPECTED = 6
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

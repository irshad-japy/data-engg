data = 5
print("Input:", repr(data))
total = 1
print("Stage 1:", 'total', repr(total))
for i in range(2,data+1): total *= i
print("Stage 2:", 'total', repr(total), 'i', repr(i))
result = total
print("Stage 3:", 'result', repr(result))

EXPECTED = 120
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

data = [4,9,2,7]
print("Input:", repr(data))
largest = data[0]
print("Stage 1:", 'largest', repr(largest))
for n in data[1:]: largest = n if n>largest else largest
print("Stage 2:", 'largest', repr(largest), 'n', repr(n))
result = largest
print("Stage 3:", 'result', repr(result))

EXPECTED = 9
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

data = ("listen", "silent")
print("Input:", repr(data))
left = sorted(data[0])
print("Stage 1:", 'left', repr(left))
right = sorted(data[1])
print("Stage 2:", 'right', repr(right))
result = left == right
print("Stage 3:", 'result', repr(result))

EXPECTED = True
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

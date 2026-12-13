data = ("aaaa", "aa")
print("Input:", repr(data))
positions = [i for i in range(len(data[0])) if data[0].startswith(data[1], i)]
print("Stage 1:", 'positions', repr(positions))
result = len(positions)
print("Stage 2:", 'result', repr(result))

EXPECTED = 3
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

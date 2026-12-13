data = 4829
print("Input:", repr(data))
digits = [int(c) for c in str(abs(data))]
print("Stage 1:", 'digits', repr(digits))
result = sum(digits)
print("Stage 2:", 'result', repr(result))

EXPECTED = 23
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

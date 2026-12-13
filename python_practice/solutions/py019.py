data = 153
print("Input:", repr(data))
digits = [int(c) for c in str(data)]
print("Stage 1:", 'digits', repr(digits))
total = sum(d**len(digits) for d in digits)
print("Stage 2:", 'total', repr(total))
result = total == data
print("Stage 3:", 'result', repr(result))

EXPECTED = True
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

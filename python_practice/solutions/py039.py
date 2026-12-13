data = (10,0)
print("Input:", repr(data))
try:
    result = data[0]/data[1]
except ZeroDivisionError:
    result = None
print("Stage 1:", 'result', repr(result))

EXPECTED = None
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

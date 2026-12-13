import math

data = (12,18)
print("Input:", repr(data))
gcd = math.gcd(*data)
print("Stage 1:", 'gcd', repr(gcd))
result = abs(data[0]*data[1])//gcd if gcd else 0
print("Stage 2:", 'result', repr(result))

EXPECTED = 36
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

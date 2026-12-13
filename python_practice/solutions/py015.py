import math

data = 15
print("Input:", repr(data))
result = [n for n in range(2,data+1) if all(n%d for d in range(2,math.isqrt(n)+1))]
print("Stage 1:", 'result', repr(result))

EXPECTED = [2, 3, 5, 7, 11, 13]
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

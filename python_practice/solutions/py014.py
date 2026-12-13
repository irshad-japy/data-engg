import math

data = 29
print("Input:", repr(data))
divisors = [i for i in range(2,math.isqrt(data)+1) if data%i==0]
print("Stage 1:", 'divisors', repr(divisors))
result = data>1 and not divisors
print("Stage 2:", 'result', repr(result))

EXPECTED = True
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

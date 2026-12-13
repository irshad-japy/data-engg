from functools import reduce

data = [2,3,4]
print("Input:", repr(data))
result = reduce(lambda a,b:a*b,data,1)
print("Stage 1:", 'result', repr(result))

EXPECTED = 24
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

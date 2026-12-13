from functools import reduce

data = [5,10,15,20]
print("Input:", repr(data))
eligible = list(filter(lambda x:x>=10,data))
print("Stage 1:", 'eligible', repr(eligible))
doubled = list(map(lambda x:x*2,eligible))
print("Stage 2:", 'doubled', repr(doubled))
result = reduce(lambda a,b:a+b,doubled,0)
print("Stage 3:", 'result', repr(result))

EXPECTED = 90
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

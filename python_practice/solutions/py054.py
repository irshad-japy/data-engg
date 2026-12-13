data = [-2,-1,0,1,2,3]
print("Input:", repr(data))
positive = [x for x in data if x>0]
print("Stage 1:", 'positive', repr(positive))
result = [x*x for x in positive]
print("Stage 2:", 'result', repr(result))

EXPECTED = [1, 4, 9]
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

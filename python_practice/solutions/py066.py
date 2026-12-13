data = [10,20,30]
print("Input:", repr(data))
result = list(map(lambda x:x*1.1,data))
print("Stage 1:", 'result', repr(result))
result = [round(x,2) for x in result]

EXPECTED = [11.0, 22.0, 33.0]
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

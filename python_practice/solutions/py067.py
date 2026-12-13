data = [1,2,3,4,5,6]
print("Input:", repr(data))
result = list(filter(lambda x:x%2==0,data))
print("Stage 1:", 'result', repr(result))

EXPECTED = [2, 4, 6]
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

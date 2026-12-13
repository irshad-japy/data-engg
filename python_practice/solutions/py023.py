data = [1,2,4,5]
print("Input:", repr(data))
n = len(data)+1
print("Stage 1:", 'n', repr(n))
expected = n*(n+1)//2
print("Stage 2:", 'expected', repr(expected))
result = expected-sum(data)
print("Stage 3:", 'result', repr(result))

EXPECTED = 3
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

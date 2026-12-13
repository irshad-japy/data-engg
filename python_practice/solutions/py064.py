data = {'A':10,'B':20}
print("Input:", repr(data))
result = {k:v*2 for k,v in data.items()}
print("Stage 1:", 'result', repr(result))

EXPECTED = {'A': 20, 'B': 40}
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

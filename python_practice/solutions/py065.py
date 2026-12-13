data = {'A':10,'B':25,'C':30}
print("Input:", repr(data))
result = {k:v for k,v in data.items() if v>=25}
print("Stage 1:", 'result', repr(result))

EXPECTED = {'B': 25, 'C': 30}
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

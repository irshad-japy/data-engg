data = {'A':10,'B':20}
print("Input:", repr(data))
out = data.copy()
print("Stage 1:", 'out', repr(out))
out['A'] = out.get('A',0)+5
print("Stage 2:", 'out', repr(out))
out['C'] = out.get('C',0)+7
print("Stage 3:", 'out', repr(out))
result = out
print("Stage 4:", 'result', repr(result))

EXPECTED = {'A': 15, 'B': 20, 'C': 7}
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

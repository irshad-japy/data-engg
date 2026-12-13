data = ({'A':10,'B':20},{'A':5,'C':7})
print("Input:", repr(data))
a,b = data
print("Stage 1:", 'a', repr(a), 'b', repr(b))
result = {k:a.get(k,0)+b.get(k,0) for k in sorted(a.keys()|b.keys())}
print("Stage 2:", 'result', repr(result))

EXPECTED = {'A': 15, 'B': 20, 'C': 7}
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

data = (['A','B'],[10,20])
print("Input:", repr(data))
pairs = list(zip(*data))
print("Stage 1:", 'pairs', repr(pairs))
result = [(i,k,v) for i,(k,v) in enumerate(pairs,1)]
print("Stage 2:", 'result', repr(result))

EXPECTED = [(1, 'A', 10), (2, 'B', 20)]
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

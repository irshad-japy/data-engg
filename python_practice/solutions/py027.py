import heapq

data = ([1,4,7],[2,3,8])
print("Input:", repr(data))
result = list(heapq.merge(*data))
print("Stage 1:", 'result', repr(result))

EXPECTED = [1, 2, 3, 4, 7, 8]
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

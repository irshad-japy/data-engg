data = [-2,1,-3,4,-1,2,1,-5,4]
print("Input:", repr(data))
current = best = data[0]
print("Stage 1:", 'current', repr(current), 'best', repr(best))
for x in data[1:]:
    current = max(x,current+x)
    best = max(best,current)
print("Stage 2:", 'current', repr(current), 'best', repr(best), 'x', repr(x))
result = best
print("Stage 3:", 'result', repr(result))

EXPECTED = 6
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

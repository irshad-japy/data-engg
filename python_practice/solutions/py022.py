data = [9,9,5,2]
print("Input:", repr(data))
ordered = sorted(set(data),reverse=True)
print("Stage 1:", 'ordered', repr(ordered))
result = ordered[1] if len(ordered)>1 else None
print("Stage 2:", 'result', repr(result))

EXPECTED = 5
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

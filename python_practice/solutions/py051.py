data = [1,2]
print("Input:", repr(data))
items = data.copy()
print("Stage 1:", 'items', repr(items))
items.append(3)
print("Stage 2:", 'items', repr(items))
items.extend([4,5])
print("Stage 3:", 'items', repr(items))
items.insert(0,0)
print("Stage 4:", 'items', repr(items))
result = items
print("Stage 5:", 'result', repr(result))

EXPECTED = [0, 1, 2, 3, 4, 5]
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

data = "banana"
print("Input:", repr(data))
unique = dict.fromkeys(data)
print("Stage 1:", 'unique', repr(unique))
result = ''.join(unique)
print("Stage 2:", 'result', repr(result))

EXPECTED = 'ban'
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

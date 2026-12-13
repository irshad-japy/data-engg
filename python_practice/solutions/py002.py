data = "Never odd or even"
print("Input:", repr(data))
clean = ''.join(c.lower() for c in data if c.isalnum())
print("Stage 1:", 'clean', repr(clean))
result = clean == clean[::-1]
print("Stage 2:", 'result', repr(result))

EXPECTED = True
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

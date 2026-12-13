data = ("Ana",)
print("Input:", repr(data))
def greet(name, greeting='Hello'):
    return f'{greeting}, {name}'
result = greet(*data)
print("Stage 2:", 'result', repr(result))

EXPECTED = 'Hello, Ana'
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

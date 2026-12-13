data = 5
print("Input:", repr(data))
def factorial(n):
    if n<2: return 1
    return n*factorial(n-1)
result = factorial(data)
print("Stage 2:", 'result', repr(result))

EXPECTED = 120
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

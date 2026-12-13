data = "order"
print("Input:", repr(data))
def uppercase(fn):
    def wrapped(value): return fn(value).upper()
    return wrapped
@uppercase
def label(value):
    return value
result = label(data)
print("Stage 3:", 'result', repr(result))

EXPECTED = 'ORDER'
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

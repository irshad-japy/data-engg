data = [10,20,30]
print("Input:", repr(data))
def total(*values):
    return sum(values)
result = total(*data)
print("Stage 2:", 'result', repr(result))

EXPECTED = 60
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

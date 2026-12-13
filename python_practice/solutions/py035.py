data = (10,3)
print("Input:", repr(data))
def make_adder(base):
    return lambda x: base+x
add = make_adder(data[0])
result = add(data[1])
print("Stage 3:", 'result', repr(result))

EXPECTED = 13
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

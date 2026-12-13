data = [1,[2,[3]],4]
print("Input:", repr(data))
def nested_sum(xs):
    return sum(nested_sum(x) if isinstance(x,list) else x for x in xs)
result = nested_sum(data)
print("Stage 2:", 'result', repr(result))

EXPECTED = 10
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

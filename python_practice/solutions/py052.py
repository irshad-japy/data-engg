data = [0,1,2,3,4,5]
print("Input:", repr(data))
middle = data[1:5]
print("Stage 1:", 'middle', repr(middle))
result = (middle,data[::2],data[::-1])
print("Stage 2:", 'result', repr(result))

EXPECTED = ([1, 2, 3, 4], [0, 2, 4], [5, 4, 3, 2, 1, 0])
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

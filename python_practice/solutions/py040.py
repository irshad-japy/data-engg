data = ["12","bad","-4"]
print("Input:", repr(data))
valid = []
print("Stage 1:", 'valid', repr(valid))
rejected = []
print("Stage 2:", 'rejected', repr(rejected))
for x in data:
    try: valid.append(int(x))
    except ValueError: rejected.append(x)
print("Stage 3:", 'valid', repr(valid), 'rejected', repr(rejected), 'x', repr(x))
result = {'valid':valid,'rejected':rejected}
print("Stage 4:", 'result', repr(result))

EXPECTED = {'valid': [12, -4], 'rejected': ['bad']}
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

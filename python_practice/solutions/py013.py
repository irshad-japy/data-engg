data = 7
print("Input:", repr(data))
seq = []
print("Stage 1:", 'seq', repr(seq))
a,b = 0,1
print("Stage 2:", 'a', repr(a), 'b', repr(b))
for _ in range(data):
    seq.append(a)
    a,b = b,a+b
print("Stage 3:", 'seq', repr(seq), 'a', repr(a), 'b', repr(b))
result = seq
print("Stage 4:", 'result', repr(result))

EXPECTED = [0, 1, 1, 2, 3, 5, 8]
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

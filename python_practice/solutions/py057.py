data = [('Ana',80),('Ben',95),('Cara',80)]
print("Input:", repr(data))
result = sorted(data,key=lambda x:(-x[1],x[0]))
print("Stage 1:", 'result', repr(result))

EXPECTED = [('Ben', 95), ('Ana', 80), ('Cara', 80)]
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

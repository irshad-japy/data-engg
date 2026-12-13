data = "data engineering rocks"
print("Input:", repr(data))
words = data.split()
print("Stage 1:", 'words', repr(words))
result = ' '.join(reversed(words))
print("Stage 2:", 'result', repr(result))

EXPECTED = 'rocks engineering data'
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

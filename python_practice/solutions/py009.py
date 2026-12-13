data = "Azure data engineering"
print("Input:", repr(data))
words = data.split()
print("Stage 1:", 'words', repr(words))
result = max(words, key=len, default='')
print("Stage 2:", 'result', repr(result))

EXPECTED = 'engineering'
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

data = "Azure Data"
print("Input:", repr(data))
vowels = [c for c in data.lower() if c in 'aeiou']
print("Stage 1:", 'vowels', repr(vowels))
result = len(vowels)
print("Stage 2:", 'result', repr(result))

EXPECTED = 5
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

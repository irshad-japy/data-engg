import re

data = "Contact a@example.com or b@test.org"
print("Input:", repr(data))
result = re.findall(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',data)
print("Stage 1:", 'result', repr(result))

EXPECTED = ['a@example.com', 'b@test.org']
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

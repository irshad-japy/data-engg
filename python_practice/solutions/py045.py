import json

data = '{"orders":[{"id":"A","amount":10},{"id":"B","amount":20}]}'
print("Input:", repr(data))
parsed = json.loads(data)
print("Stage 1:", 'parsed', repr(parsed))
result = [r['id'] for r in parsed['orders']]
print("Stage 2:", 'result', repr(result))

EXPECTED = ['A', 'B']
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

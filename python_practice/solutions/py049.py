data = [('A',1,10),('B',1,20),('A',2,15)]
print("Input:", repr(data))
latest = {}
print("Stage 1:", 'latest', repr(latest))
for key,version,value in data:
    if key not in latest or version>latest[key][0]: latest[key] = (version,value)
print("Stage 2:", 'latest', repr(latest), 'key', repr(key), 'version', repr(version), 'value', repr(value))
result = latest
print("Stage 3:", 'result', repr(result))

EXPECTED = {'A': (2, 15), 'B': (1, 20)}
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

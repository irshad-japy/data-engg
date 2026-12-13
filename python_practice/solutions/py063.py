from collections import defaultdict

data = {'A':'IT','B':'HR','C':'IT'}
print("Input:", repr(data))
groups = defaultdict(list)
print("Stage 1:", 'groups', repr(groups))
for k,v in data.items(): groups[v].append(k)
print("Stage 2:", 'groups', repr(groups), 'k', repr(k), 'v', repr(v))
result = dict(groups)
print("Stage 3:", 'result', repr(result))

EXPECTED = {'IT': ['A', 'C'], 'HR': ['B']}
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

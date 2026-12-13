from collections import defaultdict

data = [('IT',10),('HR',20),('IT',30)]
print("Input:", repr(data))
groups = defaultdict(list)
print("Stage 1:", 'groups', repr(groups))
for k,v in data: groups[k].append(v)
print("Stage 2:", 'groups', repr(groups), 'k', repr(k), 'v', repr(v))
result = {k:sum(v) for k,v in groups.items()}
print("Stage 3:", 'result', repr(result))

EXPECTED = {'IT': 40, 'HR': 20}
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

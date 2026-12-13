from collections import deque

data = ['A','B','C']
print("Input:", repr(data))
queue = deque(data)
print("Stage 1:", 'queue', repr(queue))
served = queue.popleft()
print("Stage 2:", 'queue', repr(queue), 'served', repr(served))
queue.append('D')
print("Stage 3:", 'queue', repr(queue))
result = (served,list(queue))
print("Stage 4:", 'result', repr(result))

EXPECTED = ('A', ['B', 'C', 'D'])
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

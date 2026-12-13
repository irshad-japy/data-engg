data = "{[()]}"
print("Input:", repr(data))
stack = []
print("Stage 1:", 'stack', repr(stack))
pairs = {')':'(',']':'[','}':'{'}
print("Stage 2:", 'pairs', repr(pairs))
valid = True
print("Stage 3:", 'valid', repr(valid))
for c in data:
    if c in pairs.values(): stack.append(c)
    elif c in pairs:
        if not stack or stack.pop()!=pairs[c]:
            valid = False
            break
print("Stage 4:", 'c', repr(c))
result = valid and not stack
print("Stage 5:", 'result', repr(result))

EXPECTED = True
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

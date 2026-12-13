data = ([2,7,11,15],9)
print("Input:", repr(data))
nums,target = data
print("Stage 1:", 'nums', repr(nums), 'target', repr(target))
seen = {}
print("Stage 2:", 'seen', repr(seen))
pair = None
print("Stage 3:", 'pair', repr(pair))
for i,n in enumerate(nums):
    if target-n in seen:
        pair = (seen[target-n],i)
        break
    seen[n] = i
print("Stage 4:", 'seen', repr(seen), 'pair', repr(pair), 'i', repr(i), 'n', repr(n))
result = pair
print("Stage 5:", 'result', repr(result))

EXPECTED = (0, 1)
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

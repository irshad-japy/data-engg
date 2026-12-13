data = ([1,3,5,7,9],7)
print("Input:", repr(data))
nums,target = data
print("Stage 1:", 'nums', repr(nums), 'target', repr(target))
lo,hi = 0,len(nums)-1
print("Stage 2:", 'lo', repr(lo), 'hi', repr(hi))
found = -1
print("Stage 3:", 'found', repr(found))
while lo<=hi:
    mid = (lo+hi)//2
    if nums[mid]==target:
        found = mid
        break
    if nums[mid]<target: lo = mid+1
    else: hi = mid-1
print("Stage 4:", 'lo', repr(lo), 'found', repr(found), 'mid', repr(mid))
result = found
print("Stage 5:", 'result', repr(result))

EXPECTED = 3
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

data = [5,1,4,2]
print("Input:", repr(data))
arr = data.copy()
print("Stage 1:", 'arr', repr(arr))
for end in range(len(arr)-1,0,-1):
    for i in range(end):
        if arr[i]>arr[i+1]: arr[i],arr[i+1] = arr[i+1],arr[i]
print("Stage 2:", 'arr', repr(arr), 'end', repr(end), 'i', repr(i))
result = arr
print("Stage 3:", 'result', repr(result))

EXPECTED = [1, 2, 4, 5]
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

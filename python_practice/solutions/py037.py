data = ([1,2,3,4,5],2)
print("Input:", repr(data))
def batches(items,size):
    for i in range(0,len(items),size): yield items[i:i+size]
result = list(batches(*data))
print("Stage 2:", 'result', repr(result))

EXPECTED = [[1, 2], [3, 4], [5]]
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

data = [{'id':'B','amount':20},{'id':'A','amount':20},{'id':'C','amount':5}]
print("Input:", repr(data))
result = sorted(data,key=lambda r:(-r['amount'],r['id']))
print("Stage 1:", 'result', repr(result))

EXPECTED = [{'id': 'A', 'amount': 20}, {'id': 'B', 'amount': 20}, {'id': 'C', 'amount': 5}]
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))

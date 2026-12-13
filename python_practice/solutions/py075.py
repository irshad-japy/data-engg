data = {'customer':{'id':'A'}}
print("Input:", repr(data))
customer = data.get('customer',{})
print("Stage 1:", 'customer', repr(customer))
result = (customer.get('id'),customer.get('city','Unknown'))
print("Stage 2:", 'result', repr(result))

EXPECTED = ('A', 'Unknown')
assert result == EXPECTED, (result, EXPECTED)
print("Final:", repr(result))
